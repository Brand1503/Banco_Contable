# -*- mode: python ; coding: utf-8 -*-
"""
Archivo de configuración de PyInstaller (contable_ahorros.spec)
Empaqueta el Sistema Contable GACL en un ejecutable de Windows (.exe)
100% autónomo y sin dependencias de internet.
"""

from pathlib import Path

block_cipher = None
project_root = Path(SPECPATH)

a = Analysis(
    [str(project_root / "main.py")],
    pathex=[str(project_root)],
    binaries=[],
    datas=[],
    hiddenimports=[
        "sqlite3",
        "openpyxl",
        "PySide6.QtCore",
        "PySide6.QtGui",
        "PySide6.QtWidgets",
        "PySide6.QtPrintSupport",
        "src",
        "src.database.init_db",
        "src.models.integrante",
        "src.models.ciclo_reunion",
        "src.models.prestamo",
        "src.repositories.integrante_repo",
        "src.repositories.ciclo_repo",
        "src.repositories.reunion_ahorro_repo",
        "src.repositories.prestamo_repo",
        "src.repositories.caja_repo",
        "src.services.calendario_service",
        "src.services.liquidacion_service",
        "src.utils.formatters",
        "src.utils.exporters",
        "src.ui.styles",
        "src.ui.components.scrollable",
        "src.ui.components.flow_layout",
        "src.ui.components.toast",
        "src.ui.main_window",
        "src.ui.views.dashboard_view",
        "src.ui.views.integrantes_view",
        "src.ui.views.configuracion_view",
        "src.ui.views.reuniones_ahorros_view",
        "src.ui.views.prestamos_view",
        "src.ui.views.caja_view",
        "src.ui.views.liquidacion_view",
        "src.ui.views.reportes_view",
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        "PySide6.QtWebEngineCore",
        "PySide6.QtWebEngineWidgets",
        "PySide6.QtQml",
        "PySide6.QtQuick",
        "PySide6.Qt3DCore",
        "PySide6.QtMultimedia",
        "tkinter",
    ],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name="BanquitoContable",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,  # Sin ventana negra de consola (modo escritorio puro)
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)

