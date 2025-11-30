# OCR Batch Processing Script
# This script runs OCR on multiple models and image directories

param(
    [string[]]$Models = @("gpt4o", "gpt51", "gemini"),
    [string[]]$ImagePaths = @("data/hard_split/3", "data/hard_split/4"),
    [string]$ConfigFile = "config.yml"
)

Write-Host "=" * 60 -ForegroundColor Cyan
Write-Host "OCR Batch Processing Script" -ForegroundColor Cyan
Write-Host "=" * 60 -ForegroundColor Cyan

# Check if config file exists
if (-not (Test-Path $ConfigFile)) {
    Write-Host "Error: Config file not found: $ConfigFile" -ForegroundColor Red
    exit 1
}

# Backup original config
$BackupFile = "$ConfigFile.backup"
Write-Host "`nBacking up config to: $BackupFile" -ForegroundColor Yellow
Copy-Item $ConfigFile $BackupFile -Force

# Read original config
$OriginalConfig = Get-Content $ConfigFile -Raw -Encoding UTF8

# Process each image path, alternating between models
foreach ($ImagePath in $ImagePaths) {
    Write-Host "`n" + "=" * 60 -ForegroundColor Yellow
    Write-Host "Processing image path: $ImagePath" -ForegroundColor Yellow
    Write-Host "=" * 60 -ForegroundColor Yellow

    # Check if image path exists
    if (-not (Test-Path $ImagePath)) {
        Write-Host "Warning: Path not found: $ImagePath" -ForegroundColor Red
        continue
    }

    # Process with each model
    foreach ($Model in $Models) {
        Write-Host "`n  >> Using model: $Model" -ForegroundColor Green

        # Update config file
        $ConfigContent = Get-Content $ConfigFile -Raw -Encoding UTF8

        # Replace model_name
        $ConfigContent = $ConfigContent -replace 'model_name:\s+\w+', "model_name: $Model"

        # Replace images section
        $ConfigContent = $ConfigContent -replace 'images:[\s\S]*?(?=\n\n|\noutput_format:|\nprompt:|$)', "images:`n  - $ImagePath`n"

        # Write updated config
        Set-Content $ConfigFile $ConfigContent -Encoding UTF8 -NoNewline

        # Run Python script
        Write-Host "     Running OCR..." -ForegroundColor Cyan
        python main.py

        if ($LASTEXITCODE -ne 0) {
            Write-Host "     Error: Python script failed for model=$Model, path=$ImagePath" -ForegroundColor Red
        } else {
            Write-Host "     Successfully processed with $Model" -ForegroundColor Green
        }

        Start-Sleep -Seconds 1
    }
}

# Restore original config
Write-Host "`n" + "=" * 60 -ForegroundColor Cyan
Write-Host "Restoring original config..." -ForegroundColor Yellow
Copy-Item $BackupFile $ConfigFile -Force
Remove-Item $BackupFile -Force

Write-Host "`nAll processing complete!" -ForegroundColor Green
Write-Host "Results saved to: results/{model_name}/" -ForegroundColor Green
Write-Host "=" * 60 -ForegroundColor Cyan
