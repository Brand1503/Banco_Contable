@echo off
chcp 65001 > nul
echo ============================================================================
echo   COMPILADOR DE EJECUTABLE (.EXE) - SISTEMA CONTABLE GRUPO DE AHORROS
echo ============================================================================
echo.

if exist ".venv\Scripts\python.exe" (
    set PYTHON_CMD=.venv\Scripts\python.exe
    set PIP_CMD=.venv\Scripts\pip.exe
    set PYINSTALLER_CMD=.venv\Scripts\pyinstaller.exe
) else (
    set PYTHON_CMD=python
    set PIP_CMD=pip
    set PYINSTALLER_CMD=pyinstaller
)

echo [1/3] Instalando/verificando dependencias (PySide6, openpyxl, pyinstaller)...
%PIP_CMD% install -r requirements.txt
if %errorlevel% neq 0 (
    echo [ERROR] No se pudieron instalar las dependencias.
    pause
    exit /b 1
)

echo.
echo [2/3] Empaquetando aplicacion en BanquitoContable.exe con PyInstaller...
%PYINSTALLER_CMD% --clean --noconfirm contable_ahorros.spec
if %errorlevel% neq 0 (
    echo [ERROR] Fallo el empaquetado con PyInstaller.
    pause
    exit /b 1
)

echo.
echo [3/3] Preparando carpeta de datos persistentes junto al ejecutable...
if not exist "dist\data\backups" mkdir "dist\data\backups"

echo.
echo ============================================================================
echo   COMPILACION EXITOSA
echo   Ejecutable listo en: dist\BanquitoContable.exe
echo   La base de datos SQLite se guardara automaticamente en:
echo   dist\data\contable_ahorros.db
echo ============================================================================
pause
