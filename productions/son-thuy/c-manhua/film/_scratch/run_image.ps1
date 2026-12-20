param(
  [Parameter(Mandatory=$true)][string]$Prompt,
  [Parameter(Mandatory=$true)][string]$Out,
  [Parameter(Mandatory=$true)][string]$RefsCsv
)
$Refs = @($RefsCsv -split ",")
# Wait for the shared banana browser lock, then run one image generation in the foreground.
$lock = "$env:USERPROFILE\.banana\tab.lock"
$banana = "C:/Users/tukum/.claude/skills/banana/scripts/banana.py"
$attempt = 0
while ($true) {
  $attempt++
  if (Test-Path $lock) { Start-Sleep -Seconds 12; continue }
  $argList = @("-X", "utf8", $banana, "image", "--prompt", "@$Prompt", "--out", $Out, "--size", "1920x1080", "--project", "son-thuy", "--ref") + $Refs
  $prev = $ErrorActionPreference
  $ErrorActionPreference = "Continue"
  $res = & python @argList 2>&1 | Out-String
  $code = $LASTEXITCODE
  $ErrorActionPreference = $prev
  if ($res -match "another banana run holds the browser") {
    Start-Sleep -Seconds 18
    continue
  }
  Write-Output $res.Trim()
  exit $code
}
