<#
.SYNOPSIS
    Restores community plugins, standalone skills, and example MCP config into ~/.gemini/config.
.PARAMETER Force
    Overwrite existing plugin/skill folders if they already exist.
#>
param(
    [switch]$Force
)

$ErrorActionPreference = 'Stop'
$RepoRoot = Split-Path -Parent $PSScriptRoot
$GeminiConfig = Join-Path $env:USERPROFILE '.gemini\config'
$PluginsDest = Join-Path $GeminiConfig 'plugins'
$SkillsDest = Join-Path $GeminiConfig 'skills'

New-Item -ItemType Directory -Path $PluginsDest, $SkillsDest -Force | Out-Null

# 1. Install community/custom plugins
$installedPlugins = 0
Get-ChildItem (Join-Path $RepoRoot 'plugins') -Directory | ForEach-Object {
    $target = Join-Path $PluginsDest $_.Name
    if (-not (Test-Path $target) -or $Force) {
        Copy-Item -Path $_.FullName -Destination $target -Recurse -Force
        $installedPlugins++
    }
}
Write-Host "Installed/updated $installedPlugins community plugins -> $PluginsDest"

# 2. Install standalone skills
$installedSkills = 0
Get-ChildItem (Join-Path $RepoRoot 'skills') -Directory | ForEach-Object {
    $target = Join-Path $SkillsDest $_.Name
    if (-not (Test-Path $target) -or $Force) {
        Copy-Item -Path $_.FullName -Destination $target -Recurse -Force
        $installedSkills++
    }
}
Write-Host "Installed/updated $installedSkills standalone skills -> $SkillsDest"

# 3. Copy MCP config template if no mcp_config.json exists
$mcpDest = Join-Path $GeminiConfig 'mcp_config.json'
if (-not (Test-Path $mcpDest)) {
    Copy-Item -Path (Join-Path $RepoRoot 'mcp\mcp_config.example.json') -Destination $mcpDest
    Write-Host "Created $mcpDest from template. Remember to replace YOUR_STITCH_API_KEY."
} else {
    Write-Host "Skipped mcp_config.json (already exists at $mcpDest)."
}

# 4. List Marketplace plugins to install via Antigravity Plugins Manager
$mpPath = Join-Path $RepoRoot 'config\marketplace-plugins.json'
if (Test-Path $mpPath) {
    $mp = Get-Content $mpPath -Raw | ConvertFrom-Json
    Write-Host "`nOfficial & Partner Marketplace plugins ($($mp.Count)) to enable in Plugins Manager:"
    $mp | ForEach-Object { Write-Host "  - $($_.name) ($($_.id))" }
}
