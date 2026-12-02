# Builds the challenge image and saves it to a shareable file.
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
docker build -t simple-vuln-ctf:latest .
docker save -o simple-vuln-ctf.tar simple-vuln-ctf:latest
Write-Host "Saved: $PSScriptRoot\simple-vuln-ctf.tar  (share this file with students)"
