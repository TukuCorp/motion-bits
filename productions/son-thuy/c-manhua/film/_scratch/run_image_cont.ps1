param(
  [Parameter(Mandatory=$true)][string]$Prompt,
  [Parameter(Mandatory=$true)][string]$Out,
  [Parameter(Mandatory=$true)][string]$Chat
)
# Wait for the shared banana browser lock, then run one image edit with --continue on an existing chat.
$lock = "$env:USERPROFILE\.banana\tab.lock"
$banana = "C:/Users/tukum/.claude/skills/banana/scripts/banana.py"
while ($true) {
  if (Test-Path $lock) { Start-Sleep -Seconds 10; continue }
  $argList = @("-X", "utf8", $banana, "image", "--prompt", "@$Prompt", "--out", $Out, "--size", "1920x1080", "--project", "son-thuy", "--continue", $Chat)
  $ErrorActionPreference = "Continue"
  $res = & python @argList 2>&1 | Out-String
  $code = $LASTEXITCODE
  if ($res -match "another banana run holds the browser") { Start-Sleep -Seconds 15; continue }
  Write-Output $res.Trim()
  exit $code
}
