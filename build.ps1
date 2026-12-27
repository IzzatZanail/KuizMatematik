$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$outputDir = Join-Path $projectRoot 'dist'

New-Item -ItemType Directory -Force -Path $outputDir | Out-Null
New-Item -ItemType Directory -Force -Path (Join-Path $outputDir 'icons') | Out-Null

$files = @('index.html', 'style.css', 'responsive.css', 'game.js', 'questions.js', 'manifest.webmanifest', 'sw.js')
foreach ($file in $files) {
  Copy-Item -LiteralPath (Join-Path $projectRoot $file) -Destination (Join-Path $outputDir $file) -Force
}
Copy-Item -LiteralPath (Join-Path $projectRoot 'icons\icon.svg') -Destination (Join-Path $outputDir 'icons\icon.svg') -Force
foreach ($icon in @('icon-180.png', 'icon-192.png', 'icon-512.png')) {
  Copy-Item -LiteralPath (Join-Path $projectRoot "icons\$icon") -Destination (Join-Path $outputDir "icons\$icon") -Force
}

Write-Output "Pakej pengeluaran siap: $outputDir"
