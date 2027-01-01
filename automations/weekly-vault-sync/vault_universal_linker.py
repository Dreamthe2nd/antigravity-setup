import os
import re
import sys
import json
import math
import time
import base64
import hashlib
import zipfile
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
import pymupdf as fitz

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
VAULT_DIR = os.environ.get('VAULT_PATH', os.path.expanduser('~/Vault'))
CACHE_PATH = os.environ.get('VAULT_CACHE_PATH', os.path.join(SCRIPT_DIR, 'content_index_cache.json'))
DIGEST_PATH = os.environ.get('VAULT_DIGEST_PATH', os.path.join(SCRIPT_DIR, 'vault_digest.txt'))
OLLAMA_URL = os.environ.get('OLLAMA_URL', 'http://localhost:11434/api/generate')
VISION_MODEL = os.environ.get('VISION_MODEL', 'moondream')

SKIP_DIRS = {'.obsidian', '.smart-env', '.git'}
TEXT_EXTS = {'.txt', '.json', '.canvas', '.base', '.csv', '.yaml', '.yml', '.xml', '.html', '.htm', '.py', '.js', '.ts', '.css', '.ini', '.toml', '.log'}
OFFICE_EXTS = {'.pptx', '.docx', '.xlsx'}
IMG_EXTS = {'.png', '.jpg', '.jpeg', '.webp', '.gif', '.bmp'}
PDF_EXTS = {'.pdf'}
ALL_NON_MD = TEXT_EXTS | OFFICE_EXTS | IMG_EXTS | PDF_EXTS

RELATED_RE = re.compile(r'\n+## Related Notes\n(?:- \[\[.*?\]\]\n?)*\s*$', re.S)
STOP = set(
    'the and for that this with from are was were have has had not but you your his her she they them their its our '
    'out all can will would could should into over under about more most some any such only also than then when where '
    'what which who whom whose why how one two three four five six seven eight nine ten pdf md txt json png jpg mp4 '
    'http https www com org role content user assistant message timestamp image shows screenshot picture'.split()
)
TOKEN_RE = re.compile(r'[a-zA-Z]{3,}')


def file_hash(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()[:16]


def extract_json_strings(obj):
    out = []
    if isinstance(obj, str):
        out.append(obj)
    elif isinstance(obj, list):
        for x in obj:
            out.extend(extract_json_strings(x))
    elif isinstance(obj, dict):
        for v in obj.values():
            out.extend(extract_json_strings(v))
    return out


def ollama_vision_bytes(img_bytes, prompt='Extract all visible text, formulas, and concisely describe the topic, diagram, or concepts shown in this image.'):
    b64 = base64.b64encode(img_bytes).decode('ascii')
    payload = json.dumps({
        'model': VISION_MODEL,
        'prompt': prompt,
        'images': [b64],
        'stream': False,
        'options': {'num_predict': 220, 'temperature': 0.1},
    }).encode('utf-8')
    req = urllib.request.Request(OLLAMA_URL, data=payload, headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.loads(resp.read().decode('utf-8'))
        return data.get('response', '').strip()


def extract_pdf(path):
    doc = fitz.open(path)
    parts = []
    max_pages = min(len(doc), 30)
    for i in range(max_pages):
        txt = doc[i].get_text('text').strip()
        if txt:
            parts.append(txt)
    full = '\n'.join(parts).strip()
    if len(full) >= 80:
        doc.close()
        return full[:30000], 'pymupdf'
    # Scanned PDF fallback: render first 2 pages and read with Ollama Vision
    v_parts = []
    for i in range(min(len(doc), 2)):
        pix = doc[i].get_pixmap(dpi=130)
        v_parts.append(ollama_vision_bytes(pix.tobytes('png')))
    doc.close()
    return '\n'.join(v_parts).strip(), 'pymupdf+vision'


def extract_office(path, ext):
    texts = []
    with zipfile.ZipFile(path, 'r') as z:
        for name in sorted(z.namelist()):
            if (ext == '.pptx' and name.startswith('ppt/slides/slide') and name.endswith('.xml')) or \
               (ext == '.docx' and name == 'word/document.xml') or \
               (ext == '.xlsx' and name == 'xl/sharedStrings.xml'):
                root = ET.fromstring(z.read(name))
                for elem in root.iter():
                    if elem.text and elem.text.strip():
                        texts.append(elem.text.strip())
    return ' '.join(texts)[:30000], 'zip-xml'


def extract_text_file(path, ext):
    raw = open(path, encoding='utf-8', errors='ignore').read()
    if ext in ('.json', '.canvas'):
        try:
            return ' '.join(extract_json_strings(json.loads(raw)))[:30000], 'json'
        except Exception:
            return raw[:30000], 'text'
    return raw[:30000], 'text'


def extract_image(path):
    with open(path, 'rb') as f:
        img_bytes = f.read()
    return ollama_vision_bytes(img_bytes), 'ollama-vision'


def tokenize(text, title=''):
    t = TOKEN_RE.findall(title.lower()) * 3 + TOKEN_RE.findall(text.lower())
    return [w for w in t if w not in STOP]


def main():
    os.makedirs(os.path.dirname(CACHE_PATH), exist_ok=True)
    cache = {}
    if os.path.exists(CACHE_PATH):
        with open(CACHE_PATH, 'r', encoding='utf-8') as f:
            cache = json.load(f)

    md_docs = []
    non_md_files = []
    basenames = Counter()

    for dp, dns, fns in os.walk(VAULT_DIR):
        dns[:] = [d for d in dns if d not in SKIP_DIRS]
        for f in fns:
            ext = os.path.splitext(f)[1].lower()
            p = os.path.join(dp, f)
            rel = os.path.relpath(p, VAULT_DIR)
            if ext == '.md':
                basenames[f[:-3]] += 1
                raw = open(p, encoding='utf-8', errors='ignore').read()
                clean = RELATED_RE.sub('', raw)
                toks = tokenize(re.sub(r'https?://\S+|\[\[|\]\]', ' ', clean), f[:-3])
                if len(toks) >= 10:
                    md_docs.append((rel, p, raw, Counter(toks)))
            elif ext in ALL_NON_MD:
                basenames[f] += 1
                non_md_files.append((rel, f, ext, p))

    print(f'Found {len(md_docs)} substantive .md notes and {len(non_md_files)} non-md files to index.', flush=True)

    extracted_docs = []
    counts_by_method = Counter()
    t0 = time.time()
    now = time.time()
    VISION_REFRESH_SECS = 30 * 86400  # Re-read vision/image files every ~30 days

    for idx, (rel, fname, ext, p) in enumerate(non_md_files, 1):
        try:
            h = file_hash(p)
        except PermissionError:
            continue
        cached = cache.get(h)
        is_vision_cached = cached and ('vision' in cached.get('method', ''))
        is_stale = (not cached) or (not cached.get('text')) or \
                   (not is_vision_cached) or \
                   ((now - cached.get('last_read_ts', 0)) >= VISION_REFRESH_SECS)

        if not is_stale:
            text = cached['text']
            method = cached['method'] + ' (cached)'
        else:
            try:
                if ext in PDF_EXTS:
                    text, method = extract_pdf(p)
                elif ext in OFFICE_EXTS:
                    text, method = extract_office(p, ext)
                elif ext in IMG_EXTS:
                    text, method = extract_image(p)
                else:
                    text, method = extract_text_file(p, ext)
                cache[h] = {'file': rel, 'ext': ext, 'method': method, 'text': text, 'last_read_ts': now}
                if ext in IMG_EXTS or 'vision' in method:
                    with open(CACHE_PATH, 'w', encoding='utf-8') as fh:
                        json.dump(cache, fh, ensure_ascii=False)
                    print(f'  [{idx}/{len(non_md_files)}] {rel} ({method}, {len(text)} chars)', flush=True)
            except Exception as e:
                print(f'  ERROR {rel}: {e}', flush=True)
                continue
        counts_by_method[method] += 1
        toks = tokenize(text, os.path.splitext(fname)[0])
        if len(toks) >= 4:
            extracted_docs.append((rel, fname, ext, p, Counter(toks)))

    with open(CACHE_PATH, 'w', encoding='utf-8') as fh:
        json.dump(cache, fh, ensure_ascii=False)

    print(f'Extraction done in {time.time()-t0:.1f}s. Methods: {dict(counts_by_method)}', flush=True)

    # Build TF-IDF across md_docs + extracted_docs
    all_tf = [tf for _, _, _, tf in md_docs] + [tf for _, _, _, _, tf in extracted_docs]
    N = len(all_tf)
    df = Counter()
    for tf in all_tf:
        for term in tf:
            df[term] += 1

    def to_vec(tf):
        tot = sum(tf.values()) or 1
        v = {}
        n2 = 0.0
        for term, cnt in tf.items():
            if df[term] < 2 or df[term] > N * 0.55:
                continue
            w = (cnt / tot) * math.log(N / df[term])
            v[term] = w
            n2 += w * w
        norm = math.sqrt(n2) or 1.0
        for term in v:
            v[term] /= norm
        return v

    md_vecs = [to_vec(tf) for _, _, _, tf in md_docs]
    inv_md = defaultdict(list)
    for i, v in enumerate(md_vecs):
        for term, w in v.items():
            inv_md[term].append((i, w))

    linked_by_ext = Counter()
    md_additions = defaultdict(list)
    samples = []

    for rel, fname, ext, p, tf in extracted_docs:
        v = to_vec(tf)
        scores = defaultdict(float)
        for term, wi in v.items():
            for j, wj in inv_md[term]:
                scores[j] += wi * wj
        thresh = 0.16 if ext in (IMG_EXTS | OFFICE_EXTS) else 0.18
        top = sorted(((s, j) for j, s in scores.items() if s >= thresh), reverse=True)[:3]
        if not top:
            continue
        link_target = fname if basenames[fname] == 1 else rel.replace('\\', '/')
        added_any = False
        for s, j in top:
            md_rel, md_p, md_raw, _ = md_docs[j]
            if f'[[{link_target}]]' not in md_raw and f'[[{fname}]]' not in md_raw:
                md_additions[j].append(link_target)
                added_any = True
        if added_any:
            linked_by_ext[ext] += 1
            if len(samples) < 12 and ext in (PDF_EXTS | IMG_EXTS | OFFICE_EXTS):
                samples.append((rel, [md_docs[j][0] for _, j in top[:2]]))

    updated_md = 0
    total_links = 0
    for j, targets in md_additions.items():
        md_rel, md_p, md_raw, _ = md_docs[j]
        uniq = list(dict.fromkeys(targets))
        if '## Related Notes' in md_raw:
            new_raw = md_raw.rstrip() + '\n' + '\n'.join(f'- [[{t}]]' for t in uniq) + '\n'
        else:
            new_raw = md_raw.rstrip() + '\n\n## Related Notes\n' + '\n'.join(f'- [[{t}]]' for t in uniq) + '\n'
        try:
            with open(md_p, 'w', encoding='utf-8') as fh:
                fh.write(new_raw)
            updated_md += 1
            total_links += len(uniq)
        except PermissionError:
            pass

    if '--export-digest' in sys.argv:
        lines = []
        for rel, p, raw, tf in sorted(md_docs, key=lambda x: x[0]):
            top_kw = ', '.join(w for w, _ in tf.most_common(7))
            lines.append(f'MD | {rel} | {top_kw}')
        for rel, fname, ext, p, tf in sorted(extracted_docs, key=lambda x: x[0]):
            top_kw = ', '.join(w for w, _ in tf.most_common(7))
            lines.append(f'{ext.lstrip(".").upper()} | {rel} | {top_kw}')
        with open(DIGEST_PATH, 'w', encoding='utf-8') as fh:
            fh.write('\n'.join(lines) + '\n')
        print(f'Exported ultra-compact vault digest ({len(lines)} entries, {os.path.getsize(DIGEST_PATH)//1024} KB) to {DIGEST_PATH}', flush=True)
        return

    print(f'Newly linked non-md files by type: {dict(linked_by_ext)}', flush=True)
    print(f'Vault .md notes updated: {updated_md} (+{total_links} new links)', flush=True)
    for rel, mds in samples:
        print(f'  {rel} <-> {mds}', flush=True)


def apply_links(json_path):
    mapping = json.load(open(json_path, encoding='utf-8'))
    updated = 0
    added = 0
    for rel, targets in mapping.items():
        p = os.path.join(VAULT_DIR, rel.replace('/', os.sep))
        if not os.path.exists(p) or not p.endswith('.md'):
            continue
        raw = open(p, encoding='utf-8', errors='ignore').read()
        missing = [t for t in dict.fromkeys(targets) if f'[[{t}]]' not in raw]
        if not missing:
            continue
        if '## Related Notes' in raw:
            new_raw = raw.rstrip() + '\n' + '\n'.join(f'- [[{t}]]' for t in missing) + '\n'
        else:
            new_raw = raw.rstrip() + '\n\n## Related Notes\n' + '\n'.join(f'- [[{t}]]' for t in missing) + '\n'
        try:
            with open(p, 'w', encoding='utf-8') as fh:
                fh.write(new_raw)
            updated += 1
            added += len(missing)
        except PermissionError:
            pass
    print(f'Applied conceptual links: {updated} notes updated (+{added} new links).', flush=True)


if __name__ == '__main__':
    if '--apply-links' in sys.argv:
        idx = sys.argv.index('--apply-links')
        apply_links(sys.argv[idx + 1])
    else:
        main()
