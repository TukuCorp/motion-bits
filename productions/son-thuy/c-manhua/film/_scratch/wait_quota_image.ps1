param(
  [Parameter(Mandatory=$true)][string]$Prompt,
  [Parameter(Mandatory=$true)][string]$Out,
  [Parameter(Mandatory=$true)][string]$RefsCsv,
  [int]$Tries = 6,
  [int]$WaitMinutes = 60
)
# Quota-wait rule (brief2-common hard rule 2): if the image quota is out, wait 60 minutes and try
# again, up to 6 times. This wrapper never uses --fallback; it only reruns the same plain command.
$Refs = @($RefsCsv -split ",")
$log = Join-Path $PSScriptRoot "quota_wait.log"
$lock = "$env:USERPROFILE\.banana\tab.lock"
$banana = "C:/Users/tukum/.claude/skills/banana/scripts/banana.py"
function Log($m) {
  $line = "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $m"
  Add-Content -Path $log -Value $line -Encoding UTF8
  Write-Output $line
}
$res = ""
$code = 1
for ($i = 1; $i -le $Tries; $i++) {
  $target = (Get-Date).AddMinutes($WaitMinutes)
  Log "quota retry $i/$Tries for '$Out': waiting until $($target.ToString('HH:mm:ss'))"
  while ((Get-Date) -lt $target) { Start-Sleep -Seconds 20 }
  while ($true) {
    if (Test-Path $lock) { Start-Sleep -Seconds 12; continue }
    $argList = @("-X", "utf8", $banana, "image", "--prompt", "@$Prompt", "--out", $Out, "--size", "1920x1080", "--project", "son-thuy", "--ref") + $Refs
    $ErrorActionPreference = "Continue"
    $res = & python @argList 2>&1 | Out-String
    $code = $LASTEXITCODE
    if ($res -match "another banana run holds the browser") { Start-Sleep -Seconds 18; continue }
    break
  }
  $flat = (($res -replace "\s+", " ").Trim())
  Log "attempt $i exit=$code result: $flat"
  if ($code -eq 0) { Write-Output $res.Trim(); exit 0 }
  if ($flat -notmatch "images are used up|Nano Banana 2\.1|quota") {
    Write-Output $res.Trim(); exit $code
  }
}
Log "quota still closed after $Tries tries for '$Out'"
Write-Output ($res.Trim())
exit 2
