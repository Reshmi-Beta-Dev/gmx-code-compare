# Trading Application - Developer Guide

## Overview
This is a PyQt5-based trading application with support for multiple brokers (Bybit, Interactive Brokers, and GMX integration in progress).

## Project Structure

```
source-code/
├── decompiled/              # Core application source files
│   ├── main.pyc.cdc.py     # Main entry point and app initialization
│   ├── gui.py              # PyQt5 UI definition and layout
│   ├── globals.py          # Global variables and configuration
│   ├── basicclasses.py     # UI event handlers and table models
│   ├── perpetual.py        # Bybit perpetual trading logic
│   ├── inverseperpetual.py # Bybit inverse perpetual logic
│   ├── ibcalc.py          # Interactive Brokers trading logic
│   └── IB.py              # Interactive Brokers API wrapper
├── Config.ini              # Application configuration
├── requirements.txt        # Python dependencies
├── README.md              # Original setup instructions
└── DEVELOPER_GUIDE.md     # This file
```

## Development Setup

1. **Create virtual environment:**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   # or
   source .venv/bin/activate  # Linux/Mac
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python decompiled/main.pyc.cdc.py
   ```

## Key Components

### Main Application (`main.pyc.cdc.py`)
- Application initialization and broker selection
- UI setup and event binding
- Worker thread for data fetching
- Broker-specific initialization (Bybit, IB, GMX)

### UI Components (`gui.py`)
- Complete PyQt5 UI definition
- Trading buttons, tables, input fields
- Status displays for liquidation price, average price

### Trading Logic
- `perpetual.py` - Bybit USDT perpetual contracts
- `inverseperpetual.py` - Bybit inverse (USD) contracts  
- `ibcalc.py` - Interactive Brokers integration

### Configuration (`Config.ini`)
```ini
[General]
Broker=Bybit  # or IB, or GMX

[BybitAccount]
ApiKey=your_api_key
ApiSecret=your_api_secret
Symbols=BTC,ETH
# ... other settings

[IBAccount] 
Port=7497

[GMX]
Chain=arbitrum
RpcUrl=https://arb1.arbitrum.io/rpc
PrivateKey=your_private_key
Symbols=BTC,ETH
```

## Adding New Features

### Adding a New Broker
1. Create broker class in `decompiled/` (see existing patterns)
2. Add broker initialization in `main.pyc.cdc.py`
3. Add configuration section in `Config.ini`
4. Update `make_full_symbol()` for symbol mapping

### UI Modifications
- Modify `gui.py` for layout changes
- Update event handlers in `basicclasses.py`
- Add new buttons/fields following existing patterns

### Trading Logic
- Extend existing executor classes
- Implement required methods: `buy_long()`, `buy_short()`, `cancel_all_orders()`, etc.
- Update position and liquidation calculations

## Current State
- **Bybit**: Fully functional
- **Interactive Brokers**: Functional via TWS/Gateway
- **GMX**: Basic scaffolding in place, needs full implementation

## Testing
Run with different broker configurations:
```bash
# Test with Bybit (default)
python decompiled/main.pyc.cdc.py

# Test UI only (no broker logic)
python decompiled/gui.py
```

## Notes
- This code was decompiled from a PyInstaller executable
- Some methods may be incomplete due to decompilation artifacts
- Always test thoroughly before deploying changes
- Keep the original compiled version as backup
