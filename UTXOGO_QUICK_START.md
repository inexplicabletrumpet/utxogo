# 🚀 UTXOGO - Quick Start Guide

**UTXO + GO = UTXOGO** - Where your UTXOs go!

## ⚡ 60 Second Setup

```bash
# 1. Navigate to your project folder
cd /path/to/utxogo

# 2. Initialize git
git init
git add .
git commit -m "Initial release v1.0.0 - UTXOGO"

# 3. Create repo on GitHub
# Go to: https://github.com/new
# Name: utxogo
# Click "Create repository"

# 4. Push to GitHub (replace 'yourusername')
git remote add origin https://github.com/yourusername/utxogo.git
git branch -M main
git push -u origin main
```

**Done!** Your code is now at: `https://github.com/yourusername/utxogo`

---

## 📁 Files Included (11 total)

```
✅ utxogo.html - Web interface
✅ utxogo_finder.py - CLI finder
✅ utxogo_spender.py - CLI spender (full features)
✅ api_manager.py - Multi-API backend
✅ requirements.txt - Dependencies
✅ README.md - Documentation
✅ SPENDER_GUIDE.md - Usage guide
✅ MULTI_API_GUIDE.md - API docs
✅ LICENSE - MIT License
✅ CONTRIBUTING.md - Contribution guide
✅ .gitignore - Git ignore rules
```

Plus: `archive_metadata_utxogo.json` - File hashes for blockchain archival

---

## 🎯 What is UTXOGO?

Find and spend Bitcoin SV UTXOs using:
- 🔑 Private keys (WIF format)
- 📅 Date ranges (e.g., "January 2024")
- 🔢 Block ranges (e.g., blocks 800000-801000)
- 🌐 Three API providers (Bitails, WhatsOnChain, JungleBus)

**Perfect for:**
- Wallet recovery
- Government expenditure tracking
- Data anchoring verification
- UTXO consolidation

---

## 💻 Using UTXOGO

### Web Interface (No Installation)
1. Open `utxogo.html` in browser
2. Select API provider
3. Enter private key
4. Search!

### Python CLI
```bash
# Install
pip install -r requirements.txt

# Find UTXOs
python utxogo_spender.py -k <KEY> find

# Spend UTXOs  
python utxogo_spender.py -k <KEY> spend --to <ADDRESS>

# Use different API
python utxogo_spender.py -k <KEY> --api whatsonchain find
```

---

## 🌐 After GitHub Upload

1. **Add topics**: utxo, bsv, blockchain, bitcoin-sv, wallet
2. **Create release**: v1.0.0
3. **Enable issues**: For bug reports
4. **Share**: Twitter, Reddit, Discord

Your URL: `https://github.com/yourusername/utxogo`

---

## 📚 Full Documentation

- **README.md** - Complete features and setup
- **SPENDER_GUIDE.md** - Detailed CLI usage
- **MULTI_API_GUIDE.md** - API provider comparison
- **GITHUB_UPLOAD_GUIDE.md** - Step-by-step GitHub setup

---

## 🆘 Quick Fixes

**Can't push to GitHub?**
```bash
git remote set-url origin https://github.com/yourusername/utxogo.git
```

**Need Personal Access Token?**
1. https://github.com/settings/tokens
2. Generate token (classic)
3. Check "repo"
4. Use as password

**Update username in files:**
```bash
# Find/replace 'yourusername' with your GitHub username
sed -i 's/yourusername/YOUR_USERNAME/g' README.md
```

---

## ✅ Success Checklist

After upload:
- [ ] Visit https://github.com/yourusername/utxogo
- [ ] README displays correctly
- [ ] Create release v1.0.0
- [ ] Add topics/tags
- [ ] Enable Issues
- [ ] Test web interface
- [ ] Share with community

---

**UTXOGO - Simple, Fast, Powerful! 🚀**

*Where your UTXOs go!*
