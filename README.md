# UTXOGO

![BSV](https://img.shields.io/badge/BSV-Blockchain-blue)
![Python](https://img.shields.io/badge/Python-3.7+-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

**UTXO + GO = UTXOGO** 🚀

The ultimate tool for locating and spending UTXOs (Unspent Transaction Outputs) on the Bitcoin SV blockchain. Find by private key and block range or date. Perfect for data anchoring, wallet recovery, government expenditure tracking, and UTXO management.

## 🌟 Features

- 🔑 **Private Key Support** - WIF format private keys to derive addresses
- 📅 **Date Range Filtering** - Search by specific date ranges (auto-converted to block heights)
- 🔢 **Block Range Filtering** - Search by exact block height ranges
- 💰 **Transaction Creation** - Build and sign BSV transactions
- 📡 **Broadcasting** - Send transactions to the BSV network
- 🌐 **Multi-API Support** - Choose between Bitails, WhatsOnChain, or JungleBus
- 🔄 **Auto Fallback** - Automatically tries alternate APIs if primary fails
- 📊 **Comprehensive Details** - View transaction IDs, amounts, block heights, timestamps
- 🔒 **Client-Side Security** - Web version processes private keys entirely in browser
- 📁 **CSV Export** - Export results for analysis (CLI version)
- 🧪 **Dry-Run Mode** - Test transactions without broadcasting

## 🚀 Quick Start

### Web Interface (No Installation)

1. Download `utxogo.html`
2. Open in any modern web browser
3. Select your preferred API provider (Bitails, WhatsOnChain, or JungleBus)
4. Enter your private key and search parameters
5. View your UTXOs with direct links to blockchain explorer

### Python CLI

```bash
# Install dependencies
pip install -r requirements.txt

# Find UTXOs
python utxogo_spender.py -k <YOUR_PRIVATE_KEY> find --unspent-only

# Spend UTXOs
python utxogo_spender.py -k <YOUR_PRIVATE_KEY> spend --to <RECIPIENT_ADDRESS>

# Choose API provider
python utxogo_spender.py -k <KEY> --api whatsonchain find
```

## 📦 What's Included

- **`api_manager.py`** - Multi-API backend (Bitails, WhatsOnChain, JungleBus)
- **`utxogo.html`** - Modern web interface (view-only)
- **`utxogo_finder.py`** - Python CLI finder with CSV export
- **`utxogo_spender.py`** - Full-featured transaction creator and broadcaster
- **`requirements.txt`** - Python dependencies
- **`README.md`** - This file
- **`SPENDER_GUIDE.md`** - Detailed usage guide
- **`MULTI_API_GUIDE.md`** - Multi-API documentation
- **`LICENSE`** - MIT License

## 📖 Documentation

### Basic Usage

**Find all unspent UTXOs:**
```bash
python utxogo_spender.py -k <PRIVATE_KEY> find --unspent-only
```

**Find UTXOs in specific block range:**
```bash
python utxogo_spender.py -k <PRIVATE_KEY> find \
  --start-block 800000 \
  --end-block 801000
```

**Find UTXOs by date range:**
```bash
python utxogo_spender.py -k <PRIVATE_KEY> find \
  --start-date 2024-01-01 \
  --end-date 2024-12-31
```

**Spend UTXOs:**
```bash
python utxogo_spender.py -k <PRIVATE_KEY> spend \
  --to 1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa
```

**Use different API provider:**
```bash
python utxogo_spender.py -k <KEY> --api whatsonchain find
python utxogo_spender.py -k <KEY> --api junglebus find
```

**Dry run (test without broadcasting):**
```bash
python utxogo_spender.py -k <PRIVATE_KEY> spend \
  --to <RECIPIENT_ADDRESS> \
  --dry-run
```

For complete usage documentation, see [SPENDER_GUIDE.md](SPENDER_GUIDE.md)

For multi-API documentation, see [MULTI_API_GUIDE.md](MULTI_API_GUIDE.md)

## 🏗️ Architecture

### Technology Stack

- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Backend**: Python 3.7+
- **Blockchain APIs**: Bitails.io, WhatsOnChain, JungleBus
- **Libraries**: 
  - `bitsv` - BSV transaction handling
  - `requests` - HTTP client
  - `bsv.js` - Browser-based BSV operations

### How It Works

1. **Private Key → Address**: Derives BSV address from WIF private key
2. **Query Blockchain**: Fetches transaction history via selected API
3. **Filter Results**: Applies block/date range filters
4. **UTXO Identification**: Locates outputs belonging to the address
5. **Transaction Creation**: Builds properly formatted BSV transactions
6. **Signing**: Uses ECDSA signatures to prove ownership
7. **Broadcasting**: Submits to network via selected API

## 🎯 Use Cases

### 1. Government Expenditure Tracking
Track data anchoring transactions for transparency initiatives:
```bash
python utxogo_spender.py -k <DATA_ANCHOR_KEY> find \
  --start-date 2025-01-01 \
  --end-date 2025-03-31
```

### 2. Wallet Recovery
Recover funds from old private keys:
```bash
python utxogo_spender.py -k <OLD_KEY> spend --to <NEW_ADDRESS>
```

### 3. UTXO Consolidation
Merge multiple small UTXOs into one:
```bash
python utxogo_spender.py -k <KEY> spend \
  --to <CONSOLIDATION_ADDRESS> \
  --start-date 2024-01-01
```

### 4. Transaction Auditing
Audit specific time periods:
```bash
python utxogo_spender.py -k <KEY> find \
  --start-date 2024-01-01 \
  --end-date 2024-12-31 \
  --verbose
```

## 🌐 Multi-API Support

Choose between three blockchain API providers:

| Provider | Best For | Strengths |
|----------|----------|-----------|
| **Bitails** ⭐ | Production | Scalable, shows spent status, reliable |
| **WhatsOnChain** ✅ | Verification | Independent, long-standing, stable |
| **JungleBus** 🚧 | Real-time | Subscription-based, experimental |

With automatic fallback, if one provider fails, UTXOGO automatically tries the next!

See [MULTI_API_GUIDE.md](MULTI_API_GUIDE.md) for details.

## 🔐 Security

### Critical Security Practices

- ✅ All private key operations happen locally (client-side or on your machine)
- ✅ No private keys are ever sent to external servers
- ✅ Only public blockchain queries are made to APIs
- ✅ Web version processes keys entirely in browser JavaScript
- ✅ Python version processes keys on your local computer

### Security Warnings

- ⚠️ Never share your private key with anyone
- ⚠️ Only use on trusted, secure devices
- ⚠️ Verify recipient addresses before broadcasting
- ⚠️ Test with small amounts first
- ⚠️ Use `--dry-run` mode to test transactions
- ⚠️ Audit code before using with real private keys

## 🛠️ Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)
- Modern web browser (for HTML version)

### Install Python Dependencies

```bash
pip install -r requirements.txt
```

Or manually:
```bash
pip install bitsv requests
```

## 📊 Output Examples

### Find Command
```
✓ Using Bitails as primary API provider
  (Automatic fallback enabled)
✓ Derived address: 1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa
Fetching address history from Bitails...
✓ Found 15 transactions in address history

================================================================================
UTXO SEARCH RESULTS
================================================================================

Address: 1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa
Total UTXOs found: 12
  - Unspent: 5
  - Spent: 7
Total amount: 1.23456789 BSV
Spendable amount: 0.67890123 BSV
```

### Spend Command
```
Transaction Summary:
  Total Input: 67,890,123 satoshis (0.67890123 BSV)
  Estimated Fee: 500 satoshis (0.00000500 BSV)
  Output Amount: 67,889,623 satoshis (0.67889623 BSV)

✓ Transaction broadcast successful!
  TxID: abc123def456...
  Explorer: https://bitails.io/tx/abc123def456...
```

## 🤝 Contributing

Contributions are welcome! Areas for improvement:

- [ ] HD wallet support (BIP32/BIP44)
- [ ] Multi-signature support
- [ ] Hardware wallet integration
- [ ] Testnet support toggle
- [ ] GUI desktop application
- [ ] Advanced coin selection algorithms

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚖️ Disclaimer

- This tool is provided as-is for educational and development purposes
- No warranty or guarantee of accuracy
- Users are responsible for securing their private keys
- Not financial advice
- Audit code before use with real private keys
- Always test with small amounts first

## 🔗 Links

- **Repository**: https://github.com/yourusername/utxogo
- **Bitails API**: https://bitails.io
- **WhatsOnChain API**: https://whatsonchain.com
- **BSV Documentation**: https://wiki.bitcoinsv.io

## 🙏 Acknowledgments

- **Bitails** - For providing scalable BSV blockchain API
- **WhatsOnChain** - For independent BSV blockchain explorer
- **JungleBus** - For real-time BSV blockchain services
- **bitsv** - Python library for BSV operations
- **Bitcoin SV** - For enabling unlimited blockchain scalability

## 📈 Version History

### v1.0.0 (2025-12-24)
- Initial release as UTXOGO
- Web interface with modern UI
- Python CLI with find and spend capabilities
- Multi-API support (Bitails, WhatsOnChain, JungleBus)
- Automatic fallback between providers
- Block and date range filtering
- Transaction creation and broadcasting
- CSV export functionality
- Dry-run mode for testing

---

**UTXOGO - Where your UTXOs go! 🚀**

*Track. Verify. Spend. Simple.*
