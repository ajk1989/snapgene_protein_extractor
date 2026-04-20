# Setup script for SnapGene Protein Extractor

Write-Host "Creating virtual environment..." -ForegroundColor Green

# Try to create venv
python -m venv snapgene_env

if (Test-Path "snapgene_env\Scripts\Activate.ps1") {
    Write-Host "Virtual environment created successfully!" -ForegroundColor Green
    Write-Host ""
    Write-Host "To activate the environment, run:" -ForegroundColor Yellow
    Write-Host "  .\snapgene_env\Scripts\Activate.ps1" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Then install dependencies:" -ForegroundColor Yellow
    Write-Host "  pip install -r requirements.txt" -ForegroundColor Cyan
} else {
    Write-Host "Virtual environment creation may have failed." -ForegroundColor Red
    Write-Host "Trying with conda instead..." -ForegroundColor Yellow
    conda create -n snapgene_env python=3.10 -y
    Write-Host ""
    Write-Host "To activate the conda environment, run:" -ForegroundColor Yellow
    Write-Host "  conda activate snapgene_env" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Then install dependencies:" -ForegroundColor Yellow
    Write-Host "  pip install -r requirements.txt" -ForegroundColor Cyan
}







