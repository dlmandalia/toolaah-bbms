param([ValidateSet('missing-party','purchase','delivery','rule')][string]$Example='missing-party')
$cases=@{'missing-party'='2 peti -1100 unidentified demo party';purchase='PURCHASE 1 PETI from example supplier';delivery='Is the demo delivery order proof that the bars arrived?';rule='Propose a rule for an unknown demo alias.'}
$tmp=New-Item -ItemType Directory -Path (Join-Path ([IO.Path]::GetTempPath()) ('bullion-review-'+[guid]::NewGuid()))
try{
 $schema=Join-Path $PSScriptRoot 'review-schema.json'
 $prompt="Classify one synthetic Bullion exception. Sugriva owns booking, purchases and aliases; Guha sales delivery; Shabari evidence checks; Sumantra message routing; Nala rule proposals; Hanuman mixed ownership. Use no tools. Produce only a review suggestion and a precise question in the supplied schema. No writes, no customer reply. Example: "+$cases[$Example]
 & codex exec --skip-git-repo-check --ephemeral --sandbox read-only -C $tmp.FullName --output-schema $schema -o (Join-Path $tmp.FullName 'result.json') $prompt 2>$null | Out-Null
 if($LASTEXITCODE){throw "Codex could not complete the review. Check codex login status."}
 Get-Content (Join-Path $tmp.FullName 'result.json')
}finally{foreach($f in 'result.json'){ $p=Join-Path $tmp.FullName $f; if(Test-Path -LiteralPath $p){Remove-Item -LiteralPath $p} }; if(!(Get-ChildItem -Force $tmp.FullName)){Remove-Item -LiteralPath $tmp.FullName}}

