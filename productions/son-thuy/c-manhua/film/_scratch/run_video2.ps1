param(
  [Parameter(Mandatory=$true)][string]$Prompt,
  [Parameter(Mandatory=$true)][string]$Start,
  [Parameter(Mandatory=$true)][string]$Out,
  [string]$End = "",
  [switch]$DryRun
)
# Wait for the shared banana browser lock, then run one video take (or a dry-run quote) with optional --end frame.
$lock = "$env:USERPROFILE\.banana\tab.lock"
$banana = "C:/Users/tukum/.claude/skills/banana/scripts/banana.py"
$res = ""
$code = 1
while ($true) {
  if (Test-Path $lock) { Start-Sleep -Seconds 8; continue }
  $argList = @("-X", "utf8", $banana, "video", "--prompt", "@$Prompt", "--start", $Start, "--out", $Out, "--budget", "330", "--project", "son-thuy")
  if ($End -ne "") { $argList += @("--end", $End) }
  if ($DryRun) { $argList += "--dry-run" }
  $ErrorActionPreference = "Continue"
  $res = & python @argList 2>&1 | Out-String
  $code = $LASTEXITCODE
  if ($res -match "another banana run holds the browser") { Start-Sleep -Seconds 15; continue }
  break
}
Write-Output $res.Trim()
exit $code
