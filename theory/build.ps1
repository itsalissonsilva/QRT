param([switch]$AllowDownloads, [string[]]$Documents)
$ErrorActionPreference = 'Stop'
$qrtRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$qrtManuscripts = Join-Path $qrtRoot 'manuscripts'
$qrtOutput = Join-Path $qrtRoot 'output/pdf'
$qrtLogs = Join-Path $qrtRoot 'data/build'
$qrtCache = Join-Path $qrtRoot 'tmp/tectonic-cache'
New-Item -ItemType Directory -Force -Path $qrtOutput,$qrtLogs,$qrtCache | Out-Null
if (-not $env:TECTONIC_CACHE_DIR -and (Test-Path (Join-Path $qrtCache 'bundles'))) { $env:TECTONIC_CACHE_DIR = $qrtCache }
$qrtCompiler = (Get-Command tectonic -ErrorAction Stop).Source
$qrtParts = @('spectral.bib','modular.bib','statistical.bib','gravity.bib')
$qrtBibText = ($qrtParts | ForEach-Object { Get-Content -Raw -LiteralPath (Join-Path $qrtRoot ('references/' + $_)) }) -join [Environment]::NewLine
[System.IO.File]::WriteAllText((Join-Path $qrtRoot 'references/references.bib'), $qrtBibText, [System.Text.UTF8Encoding]::new($false))
$qrtDocuments = @(
 'quantum_relational_theory',
 'spectral_geometry',
 'statistical_equilibrium',
 'operational_modular',
 'executive_summary',
 'theoretical_architecture'
)
if ($Documents) {
 foreach ($qrtRequested in $Documents) {
  if ($qrtRequested -notin $qrtDocuments) { throw "Unknown document: $qrtRequested" }
 }
 $qrtDocuments = $Documents
}
Push-Location $qrtManuscripts
try {
 foreach ($qrtDocument in $qrtDocuments) {
  $qrtArguments = @('--keep-logs','--keep-intermediates','--outdir',$qrtOutput)
  if (-not $AllowDownloads) { $qrtArguments += '--only-cached' }
  $qrtArguments += ($qrtDocument + '.tex')
  $qrtLog = Join-Path $qrtLogs ($qrtDocument + '.txt')
  & $qrtCompiler @qrtArguments *> $qrtLog
  if ($LASTEXITCODE -ne 0) {
   Get-Content -LiteralPath $qrtLog -Tail 35
   throw "Compilation failed: $qrtDocument"
  }
  Write-Output "Compiled $qrtDocument"
 }
} finally { Pop-Location }
[ordered]@{
 compiler=$qrtCompiler
 compiled_utc=[DateTime]::UtcNow.ToString('o')
 documents=$qrtDocuments
 downloads_allowed=[bool]$AllowDownloads
} | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $qrtLogs ('build_' + ($qrtDocuments -join '_') + '.json')) -Encoding utf8

