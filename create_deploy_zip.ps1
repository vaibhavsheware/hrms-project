# create_deploy_zip.ps1
# Usage: Open PowerShell in project root and run `.
eate_deploy_zip.ps1` or
# `.
eate_deploy_zip.ps1 -OutputFile hr_ms_deploy.zip`

param(
    [string]$OutputFile = "hr_ms_deploy.zip"
)

Write-Host "Creating deploy zip: $OutputFile"

$include = @(
    'main.py',
    'requirements.txt',
    'Procfile',
    'celery_app.py',
    'tasks.py',
    'resume_parser.py',
    'database.py',
    'models.py',
    'schema.py',
    'util.py',
    'jwt_util.py',
    'resume_parser.py',
    'uploads'
)

# Build list of existing items only
$items = @()
foreach ($p in $include) {
    if (Test-Path $p) { $items += $p }
}

if (Test-Path $OutputFile) { Remove-Item $OutputFile -Force }

Compress-Archive -Path $items -DestinationPath $OutputFile -Force

Write-Host "Created $OutputFile. Upload this zip in the Elastic Beanstalk console (Application > Upload and deploy)."
