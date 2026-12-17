$ErrorActionPreference='Stop'
$dir=Join-Path $env:LOCALAPPDATA 'BullionOpenBot/demo'
New-Item -ItemType Directory -Force $dir | Out-Null
$db=Join-Path $dir 'bookings.db'
$exe=Join-Path $PSScriptRoot 'bin/bullion-demo.exe'
Write-Host 'Bullion test desk. Test ledger only. Try: 2 peti -1100 demo metals'
while($true){
 $message=Read-Host 'Booking message (Enter to finish)'
 if(!$message){break}
 $evt=@{id=[guid]::NewGuid().ToString();chat='demo-booking';sender='tester';booking_date=[TimeZoneInfo]::ConvertTimeBySystemTimeZoneId([DateTime]::UtcNow,'India Standard Time').ToString('yyyy-MM-dd');text=$message}|ConvertTo-Json -Compress
 $evt | & $exe process $db
 if($LASTEXITCODE){throw 'Processing failed'}
 if((Read-Host 'Replay the same message to check duplicate protection? y/N') -eq 'y'){$evt | & $exe process $db}
}

