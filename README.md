## Control Panel — Run Instructions (Windows)

### Overview
This project is an extracted PyInstaller app with PyQt5 UI and trading integrations (Bybit and Interactive Brokers). You can run it either:
- Using the compiled entrypoint (`main.pyc`) — recommended and stable
- Using the decompiled source in `decompiled/` — for development; may need minor fixes

### Prerequisites
- Windows 10/11
- Python 3.9 (exact) installed
- PowerShell

Install Python 3.9 if needed:
```powershell
winget install --id Python.Python.3.9 -e --scope=User --silent --accept-package-agreements --accept-source-agreements
```

### 1) Create a virtual environment and install dependencies
From the project folder:
```powershell
py -3.9 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install PyQt5 ibapi requests websocket-client simplejson certifi pybit
```

### 2) Configure the application
Create or edit `Config.ini` in the project root. Example:
```ini
[General]
Broker=Bybit

[BybitAccount]
ApiKey=
ApiSecret=
Symbols=BTC,ETH
Contracts=1,2,3
NumberOfOrders=10,15,20,25
Leverages=1,2,3,4,5,10,25,50,100
InversePerpetual=0

[IBAccount]
Port=7497
```

### 3) Quick start (recommended): Run compiled entrypoint
Set environment variables for Qt and module paths, then launch the app:
```powershell
$env:PATH = "$pwd;$pwd\PyQt5;" + $env:PATH
$env:QT_PLUGIN_PATH = "$pwd\PyQt5\Qt\plugins"
$env:QT_QPA_PLATFORM_PLUGIN_PATH = "$pwd\PyQt5\Qt\plugins\platforms"
$env:PYTHONPATH = "$pwd;$pwd\PYZ-00.pyz_extracted"
$env:REQUESTS_CA_BUNDLE = "$pwd\certifi\cacert.pem"
py -3.9 .\main.pyc
```

If the window does not appear, check the taskbar for a PyQt window (it can start behind other windows).

### 4) Run decompiled sources (for development)
Decompiled modules live in `decompiled/` and have been prepared to run, but decompiled artifacts can require small manual fixes.

- GUI-only test (no broker logic):
```powershell
$env:PATH = "$pwd;$pwd\PyQt5;" + $env:PATH
$env:QT_PLUGIN_PATH = "$pwd\PyQt5\Qt\plugins"
$env:QT_QPA_PLATFORM_PLUGIN_PATH = "$pwd\PyQt5\Qt\plugins\platforms"
$env:PYTHONPATH = "$pwd\decompiled;$pwd;$pwd\PYZ-00.pyz_extracted"
python .\decompiled\gui.py
```

- Full decompiled main (experimental): use `decompiled\main.pyc.cdc.py` as the entrypoint. If you encounter syntax warnings/errors, they stem from decompilation artifacts and can be corrected in-place (e.g., stray `return` at EOF, malformed conditional signal connection). For production use, prefer the compiled entrypoint in step 3.

### 5) Build a Windows EXE from the decompiled code
Using the Python 3.9 virtual environment, install PyInstaller and build a one-folder GUI app:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install pyinstaller

# Optional: clean old build/dist
if (Test-Path .\dist\ControlPanel-Decompiled) { Remove-Item -Recurse -Force .\dist\ControlPanel-Decompiled }
if (Test-Path .\build\ControlPanel-Decompiled) { Remove-Item -Recurse -Force .\build\ControlPanel-Decompiled }

# Build EXE
python -m PyInstaller --noconfirm --name ControlPanel-Decompiled --clean --onedir --windowed decompiled\main.pyc.cdc.py --paths "decompiled" --paths "." --add-data "Config.ini;."
```

Output folder:
- `dist\ControlPanel-Decompiled\ControlPanel-Decompiled.exe`

Notes:
- `Config.ini` is loaded from the EXE folder/working dir and auto-created with defaults if missing.
- Ensure you are using Python 3.9 venv to avoid import/version issues.

### 5) Switching brokers
- Bybit (default): set `Broker=Bybit` and supply API keys in `Config.ini`.
- Interactive Brokers: set `Broker=IB` and ensure TWS/IB Gateway is running and listening on the given `Port`.

### Troubleshooting
- Qt plugin not found / app won’t start:
  - Ensure the environment variables in step 3 are set in the current PowerShell session.
- SSL certificate errors (requests/certifi):
  - Ensure `certifi` is installed and `REQUESTS_CA_BUNDLE` points to `certifi\cacert.pem` in the project.
- Bybit HTTP 409 “could not decode json” / time sync:
  - This commonly indicates local clock skew or temporary API issues. Sync system time and retry.
- Python version mismatch / bad magic number:
  - Use Python 3.9 only for this project (`py -3.9`).

### Notes
- The `decompiled/` sources are provided to enable feature development. They may not be byte-for-byte identical to the original source and can require small cleanups. The compiled `main.pyc` path remains the most reliable way to run the application.


