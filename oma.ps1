$env:ELAN_HOME = Join-Path $PSScriptRoot 'elan'
$env:PATH = (Join-Path $PSScriptRoot 'setup-bin') + ';' + (Join-Path $env:ELAN_HOME 'bin') + ';' + $env:PATH
if (-not $env:OMA_AGENT) { $env:OMA_AGENT = 'claude-code' }
if (-not $env:OMA_MODEL) { $env:OMA_MODEL = 'claude-sonnet-5-5' }
Push-Location (Join-Path $PSScriptRoot 'oma-work')
try { & 'C:\Program Files\Git\bin\bash.exe' tools/oma.sh @args } finally { Pop-Location }
