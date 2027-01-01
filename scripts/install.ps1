<#
.SYNOPSIS
    Restores Antigravity plugins, skills, and MCP templates — plus optional Android Studio, Cursor, and OpenInterpreter collections.
.PARAMETER Force
    Overwrite existing folders if they already exist.
.PARAMETER IncludeMarketplace
    Also copy the 28 official/partner Antigravity Marketplace plugins locally (normally installed via Plugins Manager).
.PARAMETER IncludeAndroidStudio
    Also restore the 44 Android Studio skills into ~/.android-studio/skills.
.PARAMETER IncludeCursor
    Also restore the 13 Cursor skills into ~/.cursor/skills-cursor.
.PARAMETER IncludeOpenInterpreter
    Also restore OpenInterpreter / Codex system skills into ~/.openinterpreter/skills/.system.
.PARAMETER All
    Enable all optional collections above.
#>
param(
    [switch]$Force,
    [switch]$IncludeMarketplace,
    [switch]$IncludeAndroidStudio,
    [switch]$IncludeCursor,
    [switch]$IncludeOpenInterpreter,
    [switch]$All
)

$ErrorActionPreference = 'Stop'
$RepoRoot = Split-Path -Parent $PSScriptRoot
$GeminiConfig = Join-Path $env:USERPROFILE '.gemini\config'
$PluginsDest = Join-Path $GeminiConfig 'plugins'
$SkillsDest = Join-Path $GeminiConfig 'skills'

if ($All) {
    $IncludeMarketplace = $true
    $IncludeAndroidStudio = $true
    $IncludeCursor = $true
    $IncludeOpenInterpreter = $true
}

function Copy-Collection($SrcDir, $DstDir, $Label) {
    if (-not (Test-Path $SrcDir)) { return }
    New-Item -ItemType Directory -Path $DstDir -Force | Out-Null
    $count = 0
    Get-ChildItem $SrcDir -Directory | ForEach-Object {
        $target = Join-Path $DstDir $_.Name
        if (-not (Test-Path $target) -or $Force) {
            Copy-Item -Path $_.FullName -Destination $target -Recurse -Force
            $count++
        }
    }
    Write-Host "Restored $count $Label -> $DstDir"
}

# Core Antigravity community plugins + standalone skills
Copy-Collection (Join-Path $RepoRoot 'plugins') $PluginsDest 'Antigravity community plugins'
Copy-Collection (Join-Path $RepoRoot 'skills') $SkillsDest 'Antigravity standalone skills'

# Optional collections
if ($IncludeMarketplace) {
    Copy-Collection (Join-Path $RepoRoot 'marketplace-plugins') $PluginsDest 'Antigravity Marketplace plugins'
}
if ($IncludeAndroidStudio) {
    Copy-Collection (Join-Path $RepoRoot 'android-studio\skills') (Join-Path $env:USERPROFILE '.android-studio\skills') 'Android Studio skills'
}
if ($IncludeCursor) {
    Copy-Collection (Join-Path $RepoRoot 'cursor\skills') (Join-Path $env:USERPROFILE '.cursor\skills-cursor') 'Cursor skills'
}
if ($IncludeOpenInterpreter) {
    Copy-Collection (Join-Path $RepoRoot 'openinterpreter\skills') (Join-Path $env:USERPROFILE '.openinterpreter\skills\.system') 'OpenInterpreter/Codex skills'
}

# Copy MCP config template if no mcp_config.json exists
$mcpDest = Join-Path $GeminiConfig 'mcp_config.json'
if (-not (Test-Path $mcpDest)) {
    Copy-Item -Path (Join-Path $RepoRoot 'mcp\mcp_config.example.json') -Destination $mcpDest
    Write-Host "Created $mcpDest from template. Remember to replace YOUR_STITCH_API_KEY."
} else {
    Write-Host "Skipped mcp_config.json (already exists at $mcpDest)."
}
