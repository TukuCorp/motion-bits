param(
  [Parameter(Mandatory=$true)][string]$Prompt,
  [Parameter(Mandatory=$true)][string]$Out,
  [int]$Bpm = 96,
  [int]$Length = 68
)
# Wait for the shared banana browser lock, then run one free Flow Music generation.
$lock = "$env:USERPROFILE\.banana\tab.lock"
$banana = "C:/Users/tukum/.claude/skills/banana/scripts/banana.py"
while ($true) {
  if (Test-Path $lock) { Start-Sleep -Seconds 8; continue }
  $argList = @("-X", "utf8", $banana, "music", "--prompt", "@$Prompt", "--out", $Out, "--bpm", "$Bpm", "--length", "$Length", "--project", "son-thuy")
  $ErrorActionPreference = "Continue"
  $res = & python @argList 2>&1 | Out-String
  $code = $LASTEXITCODE
  if ($res -match "another banana run holds the browser") { Start-Sleep -Seconds 15; continue }
  Write-Output $res.Trim()
  exit $code
}
