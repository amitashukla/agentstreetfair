# Setup Guide - Agent Street Fair Workshop

Complete installation and configuration instructions for Listing Agent Luna.

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Installation](#installation)
3. [API Setup](#api-setup)
4. [Verification](#verification)
5. [Troubleshooting](#troubleshooting)

---

## Prerequisites

### System Requirements

- **Python 3.11 or higher** (check with `python --version`)
- **Git** for cloning the repository
- **Internet connection** for API calls
- **Text editor** (VS Code, PyCharm, Sublime, etc.)

### Accounts Needed

1. **Anthropic Account**
   - Sign up at: https://console.anthropic.com/
   - Free tier includes API credits
   - Credit card required but won't be charged without usage

2. **Shopify Partner Account** (free)
   - Sign up at: https://www.shopify.com/partners
   - Allows creating development stores for free
   - No credit card required

---

## Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-org/agent-street-fair.git
cd agent-street-fair
```

### Step 2: Create Virtual Environment

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
```

You should see `(venv)` in your terminal prompt.

### Step 3: Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**Expected output:**
```
Successfully installed anthropic-0.39.0 python-dotenv-1.0.0 requests-2.31.0 Pillow-10.0.0 pytest-7.4.0...
```

### Step 4: Verify Installation

```bash
python -c "import anthropic; print('Anthropic installed:', anthropic.__version__)"
```

Should print: `Anthropic installed: 0.39.0` (or higher)

---

## API Setup

### Anthropic API Key

1. **Get Your API Key:**
   - Visit: https://console.anthropic.com/settings/keys
   - Click "Create Key"
   - Name it: "Agent Street Fair Workshop"
   - Copy the key (starts with `sk-ant-`)

2. **Keep It Secure:**
   - Never commit API keys to git
   - Don't share keys publicly
   - Store in `.env` file (gitignored)

### Shopify Credentials

See [api_setup_instructions.md](api_setup_instructions.md) for detailed Shopify setup.

**Quick version:**

1. Create development store in Shopify Partners dashboard
2. Install a custom app in your store
3. Configure permissions: `read_products`, `write_products`
4. Copy admin API access token

### Environment Configuration

1. **Copy the example file:**
   ```bash
   cp .env.example .env
   ```

2. **Edit `.env` with your credentials:**
   ```bash
   # Use your favorite editor
   nano .env
   # or
   code .env
   # or
   vim .env
   ```

3. **Fill in your values:**
   ```env
   # Anthropic API Configuration
   ANTHROPIC_API_KEY=sk-ant-your-actual-key-here

   # Shopify Configuration
   SHOPIFY_STORE_URL=your-dev-store.myshopify.com
   SHOPIFY_ACCESS_TOKEN=shpat_your-actual-token-here
   SHOPIFY_API_VERSION=2024-01

   # Luna Configuration (defaults are fine for workshop)
   LUNA_AUTO_PUBLISH=false
   LUNA_PRICE_MARKUP=0.15
   LUNA_MAX_DESCRIPTION_LENGTH=500
   LUNA_WORKSHOP_MODE=true
   ```

4. **Save and close** the file

---

## Verification

### Run the Setup Checker

```bash
python verify_setup.py
```

**What it checks:**
- ✅ Python version
- ✅ Dependencies installed
- ✅ `.env` file exists and configured
- ✅ Anthropic API connection
- ✅ Shopify API connection
- ✅ Sample data present
- ✅ Directory structure

**Success looks like:**
```
╔══════════════════════════════════════════════════════════╗
║     Agent Street Fair - Setup Verification               ║
╚══════════════════════════════════════════════════════════╝

Checking Python Version:
✅ Python 3.11.5 detected

Checking Dependencies:
✅ anthropic installed
✅ python-dotenv installed
✅ requests installed
✅ Pillow installed
✅ pytest installed

Checking Environment File:
✅ .env file exists
✅ ANTHROPIC_API_KEY configured
✅ SHOPIFY_STORE_URL configured
✅ SHOPIFY_ACCESS_TOKEN configured

Checking Anthropic API:
✅ Anthropic API connection successful

Checking Shopify API:
✅ Shopify API connection successful (Store: My Dev Store)

Checking Sample Data:
✅ Sample product directory exists
✅   silver_pendant.jpg found
✅   ceramic_earrings.jpg found
✅   brass_bracelet.jpg found
✅   product_details.json found

Checking Directory Structure:
✅ src/agent/ exists
✅ src/tools/ exists
✅ tests/ exists
✅ data/sample_products/ exists
✅ docs/ exists

════════════════════════════════════════════════════════════
Summary
════════════════════════════════════════════════════════════

🎉 All checks passed! You're ready for the workshop!

Next steps:
  1. Read docs/setup_guide.md for detailed instructions
  2. Review docs/architecture_overview.md to understand Luna's design
  3. Start implementing: open src/agent/luna.py
  4. Run tests as you build: pytest tests/ -v

Ready to build Luna? Let's go! 🚀
```

### Test Individual Components

**Test Anthropic Connection:**
```bash
python -m src.tools.image_analyzer
```

**Test Shopify Connection:**
```bash
python -m src.tools.shopify_creator
```

---

## Troubleshooting

### Common Issues

#### "ANTHROPIC_API_KEY not found"

**Cause:** `.env` file not loaded or key not set

**Solutions:**
1. Check `.env` file exists: `ls -la .env`
2. Check key is set: `cat .env | grep ANTHROPIC_API_KEY`
3. Make sure you saved the file after editing
4. Try reactivating virtual environment
5. Try running from project root directory

#### "Invalid API key"

**Cause:** API key is incorrect or expired

**Solutions:**
1. Double-check you copied the full key (starts with `sk-ant-`)
2. Generate a new key at console.anthropic.com
3. Make sure there are no extra spaces or quotes in `.env`

#### "Shopify API error 401"

**Cause:** Invalid access token or permissions

**Solutions:**
1. Verify token in Shopify admin
2. Check permissions include `read_products` and `write_products`
3. Ensure you're using Admin API token, not Storefront API
4. See [api_setup_instructions.md](api_setup_instructions.md) for details

#### "Module not found: anthropic"

**Cause:** Virtual environment not activated or dependencies not installed

**Solutions:**
1. Activate venv: `source venv/bin/activate` (Mac/Linux) or `venv\Scripts\activate` (Windows)
2. Install dependencies: `pip install -r requirements.txt`
3. Check you're in the right directory: `pwd` should show `agent-street-fair`

#### "Sample images not found"

**Cause:** Sample data missing from repository

**Solutions:**
1. Re-clone repository
2. Or download sample images separately
3. Or use your own images in `data/my_products/`

#### Tests timing out

**Cause:** API calls can be slow, especially web search

**Solutions:**
1. Increase timeout: `pytest --timeout=120`
2. Run only fast tests: `pytest -m "not slow"`
3. Check internet connection
4. Try again (sometimes APIs are just slow)

---

## Next Steps

Once setup is complete:

1. **Read the Architecture Overview**
   - [docs/architecture_overview.md](architecture_overview.md)
   - Understand how Luna works

2. **Start Implementing**
   - Open `src/agent/luna.py`
   - Follow TODO comments
   - Implement one method at a time

3. **Test As You Go**
   - Run tests after each implementation
   - Use sample images to validate

4. **Ask for Help**
   - Workshop facilitators
   - Team members
   - Check [troubleshooting.md](troubleshooting.md)

---

## Workshop Schedule

### Session 1: Build (2-3 hours)
- ✅ Setup (you just did this!)
- Architecture design
- Implement image analyzer
- Implement price researcher
- Build main agent
- Test on sample products

### Session 2: Deploy (2 hours)
- Pre-demo checklist
- Photo your products
- Run Luna live
- Interact with customers
- Document observations
- Retrospective

---

## Resources

- **Anthropic Docs:** https://docs.anthropic.com/
- **Claude Vision:** https://docs.anthropic.com/claude/docs/vision
- **Shopify API:** https://shopify.dev/docs/api/admin-rest
- **Project Vend:** https://www.anthropic.com/research/building-effective-agents
- **Python Docs:** https://docs.python.org/3/

---

**Questions?** Ask workshop facilitators or check [troubleshooting.md](troubleshooting.md)

**Ready to build?** Start with [architecture_overview.md](architecture_overview.md)
