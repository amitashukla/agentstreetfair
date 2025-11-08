# Troubleshooting Guide

Common issues and solutions for the Agent Street Fair workshop.

## Table of Contents

- [Setup Issues](#setup-issues)
- [API Connection Issues](#api-connection-issues)
- [Implementation Issues](#implementation-issues)
- [Testing Issues](#testing-issues)
- [Runtime Issues](#runtime-issues)
- [Session 2 Issues](#session-2-issues)

---

## Setup Issues

### Python Version Too Old

**Error:** `Python 3.10 detected, but 3.11+ required`

**Solution:**
1. Download Python 3.11+ from https://python.org
2. Install it
3. Create new virtual environment: `python3.11 -m venv venv`
4. Activate and reinstall dependencies

### Virtual Environment Not Working

**Error:** `Command 'pip' not found` or modules not found

**Solution:**
1. Make sure you activated venv:
   - Mac/Linux: `source venv/bin/activate`
   - Windows: `venv\Scripts\activate`
2. You should see `(venv)` in prompt
3. Reinstall if needed: `pip install -r requirements.txt`

### Dependencies Won't Install

**Error:** Build errors or permission denied

**Solutions:**
1. Upgrade pip first: `pip install --upgrade pip`
2. Install build tools:
   - Mac: `xcode-select --install`
   - Ubuntu: `sudo apt install python3-dev`
   - Windows: Install Visual C++ Build Tools
3. Try again: `pip install -r requirements.txt`

---

## API Connection Issues

### Anthropic API

#### "API key not found"

**Cause:** `.env` file missing or not loaded

**Fix:**
```bash
# Check .env exists
ls -la .env

# If not, create it
cp .env.example .env

# Edit with your key
nano .env
```

#### "Invalid API key"

**Cause:** Wrong key or malformed

**Fix:**
1. Get new key at console.anthropic.com
2. Copy the ENTIRE key (starts with `sk-ant-`)
3. Paste in `.env` with NO quotes:
   ```env
   ANTHROPIC_API_KEY=sk-ant-your-actual-key-here
   ```
4. Save file

#### "Rate limit exceeded"

**Cause:** Too many API requests

**Fix:**
1. Wait 60 seconds
2. Use tier limits wisely
3. Add delays between batch requests
4. Consider upgrading API tier if needed

### Shopify API

#### "401 Unauthorized"

**Cause:** Invalid token or wrong scopes

**Fix:**
1. Verify token in `.env` starts with `shpat_`
2. Check Shopify admin → Apps → Luna Agent API
3. Verify scopes include `read_products`, `write_products`
4. If unsure, recreate app and get new token

#### "404 Store not found"

**Cause:** Wrong store URL

**Fix:**
```env
# Correct format (no https, no /admin):
SHOPIFY_STORE_URL=yourstore.myshopify.com

# WRONG:
SHOPIFY_STORE_URL=https://yourstore.myshopify.com/admin
```

#### "Store is password protected"

**Cause:** Development store has storefront password

**Fix:**
1. Go to Shopify admin → Online Store → Preferences
2. Scroll to "Password protection"
3. Disable password (not needed for API access)

---

## Implementation Issues

### NotImplementedError

**Error:** `create_listing_from_photo() not yet implemented!`

**Cause:** You haven't implemented the TODO methods yet

**Fix:**
1. This is expected! It means you need to implement the code
2. Open `src/agent/luna.py`
3. Find the TODO comments
4. Follow the hints to implement each method
5. Run tests to validate: `pytest tests/test_end_to_end.py -v`

### Import Errors

**Error:** `ModuleNotFoundError: No module named 'src'`

**Cause:** Running from wrong directory

**Fix:**
1. `cd` to project root (agent-street-fair/)
2. Run from there: `python run_luna.py ...`
3. Or use module syntax: `python -m src.agent.luna`

### JSON Parsing Errors

**Error:** `Failed to parse JSON: Expecting value: line 1 column 1`

**Cause:** Claude returned non-JSON response

**Fix:**
1. Check your prompt asks for JSON explicitly
2. Add instructions to return "ONLY JSON, no markdown"
3. Clean response text:
   ```python
   response_text = response_text.strip()
   if response_text.startswith("```json"):
       response_text = response_text.split("```json")[1].split("```")[0]
   ```

---

## Testing Issues

### Tests Time Out

**Error:** `Timeout: test exceeded 60 seconds`

**Cause:** API calls (especially web search) can be slow

**Fix:**
1. Increase timeout: `pytest --timeout=120`
2. Run only fast tests: `pytest -m "not slow"`
3. Check internet connection
4. Try again later (APIs vary in speed)

### Tests Fail with "Sample image not found"

**Cause:** Sample images missing from data/

**Fix:**
1. Check files exist:
   ```bash
   ls -la data/sample_products/
   ```
2. Should see:
   - silver_pendant.jpg
   - ceramic_earrings.jpg
   - brass_bracelet.jpg
3. If missing, re-clone repository or use your own images

### Import Errors in Tests

**Error:** `ImportError: cannot import name 'analyze_image'`

**Cause:** Module not found or syntax error

**Fix:**
1. Check file exists: `ls src/tools/image_analyzer.py`
2. Check for syntax errors: `python -m py_compile src/tools/image_analyzer.py`
3. Make sure `__init__.py` files exist in all package directories

---

## Runtime Issues

### "Image not found"

**Error:** `FileNotFoundError: Image not found: product.jpg`

**Cause:** Wrong path or file doesn't exist

**Fix:**
1. Use absolute paths or paths from project root:
   ```bash
   python run_luna.py --image data/sample_products/silver_pendant.jpg
   ```
2. Check file exists: `ls -la data/sample_products/silver_pendant.jpg`
3. Check file permissions

### Vision API Errors

**Error:** `Invalid image format` or `Image too large`

**Cause:** Unsupported format or size

**Fix:**
1. Use JPEG or PNG only
2. Keep images under 5MB
3. Resize if needed:
   ```python
   from PIL import Image
   img = Image.open('large.jpg')
   img.thumbnail((2000, 2000))
   img.save('resized.jpg')
   ```

### Web Search Returns No Results

**Cause:** Search query too specific or network issues

**Fix:**
1. Check internet connection
2. Broaden search terms
3. Try manual search on Google to verify products exist
4. Adjust query building in `price_researcher.py`

### Pricing Seems Wrong

**Cause:** Web search found inappropriate comparisons

**Fix:**
1. Check the `reasoning` field in pricing response
2. Verify search query makes sense for your product
3. Adjust search terms to be more specific
4. Add filtering in your prompts (e.g., "handmade artisan jewelry")

---

## Session 2 Issues

### Luna Creating Wrong Listings

**Problem:** Titles, prices, or descriptions don't make sense

**Quick Fix:**
1. Run `python stop_luna.py` to check status
2. Remember: All listings are DRAFTS
3. Review in Shopify admin
4. Delete problematic drafts
5. Adjust prompts or configuration

**Long-term Fix:**
1. Document in `docs/observations.md`
2. Identify the root cause:
   - Image analysis wrong? → Adjust vision prompt
   - Pricing off? → Adjust search query or markup
   - Description generic? → Improve template
3. Make incremental changes
4. Test on sample products before production

### Too Many Drafts Created

**Problem:** Ran batch processing by accident

**Fix:**
1. Go to Shopify admin → Products
2. Filter by Status: Draft
3. Select all unwanted drafts
4. Bulk Actions → Delete products
5. Or use `stop_luna.py` and choose delete option

### Can't Find Draft in Shopify

**Problem:** Preview URL doesn't work

**Fix:**
1. Copy the product ID from Luna's output
2. Go to: `https://YOURSTORE.myshopify.com/admin/products/PRODUCT_ID`
3. Or search in admin: Products → search by title
4. Check Status filter includes "Draft"

---

## General Debugging Tips

### Enable Verbose Mode

```bash
python run_luna.py --image product.jpg --verbose
```

Shows detailed execution info.

### Check Logs

Add print statements to see what's happening:
```python
print(f"DEBUG: product_info = {product_info}")
print(f"DEBUG: pricing = {pricing}")
```

### Use Interactive Python

Test components interactively:
```python
python
>>> from src.tools.image_analyzer import analyze_image
>>> import anthropic
>>> client = anthropic.Anthropic(api_key="...")
>>> result = analyze_image("data/sample_products/silver_pendant.jpg", client)
>>> print(result)
```

### Isolate the Problem

Test each component separately:
1. Image analysis: `python -m src.tools.image_analyzer`
2. Pricing: `python -m src.tools.price_researcher`
3. Shopify: `python -m src.tools.shopify_creator`
4. Full agent: `python -m src.agent.luna`

---

## Getting Help

### During Workshop

1. **Ask Your Team** - Collaboration is encouraged!
2. **Check This File** - Common issues documented here
3. **Ask Facilitators** - That's what we're here for
4. **Check Documentation**:
   - [setup_guide.md](setup_guide.md)
   - [api_setup_instructions.md](api_setup_instructions.md)
   - [architecture_overview.md](architecture_overview.md)

### After Workshop

1. **GitHub Issues** - File an issue in the repository
2. **Anthropic Docs** - https://docs.anthropic.com/
3. **Shopify Docs** - https://shopify.dev/docs
4. **Community** - Discord/Slack if provided

---

## Common Error Messages

| Error | Likely Cause | Quick Fix |
|-------|--------------|-----------|
| `ModuleNotFoundError` | Wrong directory or venv not activated | `cd` to project root, activate venv |
| `FileNotFoundError` | Wrong path | Use absolute or project-relative paths |
| `401 Unauthorized` | Invalid API credentials | Check `.env` file |
| `NotImplementedError` | TODO not implemented | Implement the method! |
| `JSONDecodeError` | Claude returned non-JSON | Clean response, improve prompt |
| `Timeout` | API call too slow | Increase timeout, check connection |
| `Rate limit exceeded` | Too many API calls | Wait, add delays |
| `Image too large` | File size > 5MB | Resize image |

---

## Still Stuck?

**Didn't find your issue here?**

1. Run `python verify_setup.py` for diagnosis
2. Check error message carefully for clues
3. Google the specific error (often finds solutions)
4. Ask for help - include:
   - Full error message
   - What you were trying to do
   - What you've already tried
   - Relevant code snippet

Remember: **Debugging is part of learning!** Every error teaches you something about how the system works.
