# Restart the Kaggle experiment runner if it is not alive.
# Registered as a Windows Scheduled Task; does NOT call Claude.
$ErrorActionPreference = "SilentlyContinue"
$repo = "F:\Tac_tu_thong_minh_Robot\Project\marl-battle-zones"
$lock = Join-Path $repo "experiments\runner.lock"
$alive = $false
if (Test-Path $lock) {
    $id = (Get-Content $lock | Select-Object -First 1).Trim()
    if ($id -match '^\d+$') {
        if (Get-Process -Id ([int]$id) -ErrorAction SilentlyContinue) { $alive = $true }
    }
}
if (-not $alive) {
    $py = (Get-Command python).Source
    Start-Process -FilePath $py `
        -ArgumentList "scripts\experiment_runner.py", "--run", "--poll-seconds", "90" `
        -WorkingDirectory $repo -WindowStyle Hidden `
        -RedirectStandardOutput "$env:TEMP\experiment_run_auto.log" `
        -RedirectStandardError "$env:TEMP\experiment_run_auto.err.log"
}
