param([string]$RepoRoot, [switch]$Json, [switch]$Strict)
$ErrorActionPreference = 'Stop'
if (-not $RepoRoot) { $RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path }
# Python/PyYAML are required; unavailable execution must fail the parent gate.
# Prefer `python`: on Windows, `python3` can be a Microsoft Store stub.
$interpreter = @('python', 'python3') | Where-Object { Get-Command $_ -ErrorAction SilentlyContinue } | Select-Object -First 1
if (-not $interpreter) { throw 'Neither python nor python3 is on PATH; the frontmatter check cannot run.' }
& $interpreter (Join-Path $PSScriptRoot 'check_frontmatter_yaml.py') --root $RepoRoot
exit $LASTEXITCODE
