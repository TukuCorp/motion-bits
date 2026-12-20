$p = Join-Path $PSScriptRoot "shapeA.txt"
$t = [System.IO.File]::ReadAllText($p)
$clean = ($t -replace "[^\x09\x0A\x0D\x20-\x7E]", "")
Write-Output $clean
