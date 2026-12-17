$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
foreach ($name in 'bullion-native','bullion-sinks') {
    $worker = Join-Path $PSScriptRoot ($name + '.exe')
    if (!(Get-Process $name -ErrorAction SilentlyContinue | Where-Object Path -eq $worker)) {
        Start-Process -FilePath $worker -ArgumentList 'worker' -WorkingDirectory $PSScriptRoot -WindowStyle Hidden
    }
}
if ((Test-Path (Join-Path $PSScriptRoot 'role-service.json')) -and
    !(Get-Process bullion-specialists -ErrorAction SilentlyContinue | Where-Object Path -eq (Join-Path $PSScriptRoot 'bullion-specialists.exe'))) {
    Start-Process -FilePath (Join-Path $PSScriptRoot 'bullion-specialists.exe') -ArgumentList 'role-worker' -WorkingDirectory $PSScriptRoot -WindowStyle Hidden
}
$adapter = Join-Path $PSScriptRoot 'bullion-whatsapp.exe'
if (Get-Process bullion-whatsapp -ErrorAction SilentlyContinue | Where-Object Path -eq $adapter) {
    Write-Host 'The WhatsApp listener is already running.'
    exit 0
}
& $adapter -pair -dedicated -router (Join-Path $PSScriptRoot 'bullion-router.exe')
exit $LASTEXITCODE

