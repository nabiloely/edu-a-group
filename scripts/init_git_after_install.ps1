param(
    [Parameter(Mandatory = $true)]
    [string] $RemoteUrl
)

$ErrorActionPreference = "Stop"

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    throw "Git is not installed or is not available in PATH."
}

git init
git branch -M main
git add .
git commit -m "Prepare edu-a-group Odoo.sh custom addons"
git remote add origin $RemoteUrl
git push -u origin main
git checkout -b staging
git push -u origin staging

Write-Host "Created and pushed main and staging branches."

