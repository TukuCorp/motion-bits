param(
  [Parameter(Mandatory=$true)][string]$Prompt,
  [Parameter(Mandatory=$true)][string]$Start,
  [Parameter(Mandatory=$true)][string]$Out
)
# Wait for the shared banana browser lock, then run one paid video take (budget 330, project son-thuy).
# Retries only when the lock was held by another run; any other outcome is printed once and returned
# (never re-run a paid take automatically: on a paid download failure banana.py tells us to use `fetch`).
$lock = "$env:USERPROFILE\.banana\tab.lock"
$banana = "C:/Users/tukum/.claude/skills/banana/scripts/banana.py"
$res = ""
$code = 1
while ($true) {
  if (Test-Path $lock) { Start-Sleep -Seconds 8; continue }
  $argList = @("-X", "utf8", $banana, "video", "--prompt", "@$Prompt", "--start", $Start, "--out", $Out, "--budget", "330", "--project", "son-thuy")
  $ErrorActionPreference = "Continue"
  $res = & python @argList 2>&1 | Out-String
  $code = $LASTEXITCODE
  if ($res -match "another banana run holds the browser") { Start-Sleep -Seconds 15; continue }
  break
}
Write-Output $res.Trim()
exit $code
