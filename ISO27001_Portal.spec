# -*- mode: python ; coding: utf-8 -*-
from PyInstaller.utils.hooks import collect_data_files, collect_submodules

pptx_datas = collect_data_files('pptx')
fpdf_datas = collect_data_files('fpdf')
email_val_datas = collect_data_files('email_validator')

datas = [
    ('app/templates', 'app/templates'),
    ('app/static', 'app/static'),
] + pptx_datas + fpdf_datas + email_val_datas

hiddenimports = (
    [
        'psycopg2',
        'psycopg2.extras',
        'sqlalchemy.dialects.postgresql',
        'sqlalchemy.dialects.postgresql.psycopg2',
        'sqlalchemy.sql.default_comparator',
        'flask_sqlalchemy',
        'flask_login',
        'flask_migrate',
        'flask_wtf',
        'wtforms',
        'wtforms.validators',
        'email_validator',
        'waitress',
        'lxml',
        'lxml.etree',
        'lxml._elementpath',
        'pptx',
        'fpdf',
        'fontTools',
        'PIL',
        'PIL.Image',
        'PIL.ImageDraw',
        'PIL.ImageFont',
    ]
    + collect_submodules('app')
    + collect_submodules('pptx')
)

a = Analysis(
    ['desktop_launcher.py'],
    pathex=['.'],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=['tkinter', 'matplotlib', 'numpy', 'scipy', 'pandas', 'pytest'],
    noarchive=False,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='ISO27001_Portal',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='iconos/iso27001.ico',
)
