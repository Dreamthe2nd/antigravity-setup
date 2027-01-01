---
name: shadergradient
description: "Add and customize animated 3D WebGL shader gradients in React and Next.js using ShaderGradient (ruucm/shadergradient)."
---

# ShaderGradient

Use this skill when integrating animated 3D WebGL gradients with **ShaderGradient** (`https://shadergradient.co`, `https://github.com/ruucm/shadergradient`).

## Installation
```bash
npm install @shadergradient/react @react-three/fiber three three-stdlib camera-controls
```

## Usage Pattern (React / Next.js)
```tsx
'use client';
import { ShaderGradientCanvas, ShaderGradient } from '@shadergradient/react';

export function GradientHero() {
  return (
    <ShaderGradientCanvas style={{ position: 'absolute', inset: 0, pointerEvents: 'none' }}>
      <ShaderGradient
        type="waterPlane"
        color1="#ff5005"
        color2="#dbba95"
        color3="#d0bce1"
        uSpeed={0.3}
        uStrength={2.5}
        uDensity={1.2}
      />
    </ShaderGradientCanvas>
  );
}
```

## Best Practices & Compatibility
- Built on top of **React Three Fiber** and Three.js; ensure `three` and `@react-three/fiber` versions match your React version.
- Set `pointerEvents: 'none'` on background gradient canvases so foreground UI remains clickable.
- Respect `prefers-reduced-motion` by setting `animate="off"` or lowering `uSpeed` to `0`.
