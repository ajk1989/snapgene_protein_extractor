@echo off
REM Setup script for SnapGene Protein Extractor

echo Creating virtual environment...
python -m venv snapgene_env

if exist snapgene_env\Scripts\Activate.bat (
    echo Virtual environment created successfully!
    echo.
    echo To activate the environment, run:
    echo   snapgene_env\Scripts\Activate.bat
    echo.
    echo Then install dependencies:
    echo   pip install -r requirements.txt
) else (
    echo ERROR: Virtual environment creation failed!
    echo Trying with conda instead...
    conda create -n snapgene_env python=3.10 -y
    echo.
    echo To activate the conda environment, run:
    echo   conda activate snapgene_env
    echo.
    echo Then install dependencies:
    echo   pip install -r requirements.txt
)

pause







