param(
    [ValidateSet("all", "agents", "antigravity", "claude", "opencode")]
    [string]$Target = "all",
    [switch]$DryRun,
    [switch]$Uninstall
)

$ErrorActionPreference = "Stop"
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path

$argsList = @("$scriptDir\scripts\install.py", "--target", $Target)
if ($DryRun) { $argsList += "--dry-run" }
if ($Uninstall) { $argsList += "--uninstall" }

python @argsList
exit $LASTEXITCODE
