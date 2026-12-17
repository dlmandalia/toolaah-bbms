param([switch]$Fixture, [switch]$Retry, [switch]$Pair, [switch]$Identify,
      [string]$TestChat, [string]$TestSender)
$ErrorActionPreference = 'Stop'
$router = Join-Path $PSScriptRoot 'bullion-router.exe'
$adapter = Join-Path $PSScriptRoot 'bullion-whatsapp.exe'
if ($Fixture) { & $adapter -router $router -fixture }
elseif ($Retry) { & $router --retry }
elseif ($Pair -and $Identify) { & $adapter -router $router -pair -identify-test }
elseif ($Pair -and $TestChat -and $TestSender) {
    & $adapter -router $router -pair -test-chat $TestChat -test-sender $TestSender
}
elseif ($Pair -and !$TestChat -and !$TestSender) { & $adapter -router $router -pair -dedicated }
elseif ($Pair) { throw 'Supply both filters for restricted mode.' }
else { & $router --status }
exit $LASTEXITCODE

