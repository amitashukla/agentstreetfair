# Shopify API Setup Instructions

Step-by-step guide to getting your Shopify development store and API credentials for the workshop.

## Overview

For this workshop, you'll create a **free development store** through Shopify Partners. This gives you a full Shopify store for testing without any costs.

**Time required:** 15-20 minutes

---

## Part 1: Create Shopify Partner Account

### Step 1: Sign Up

1. Visit: https://www.shopify.com/partners
2. Click **"Join Now"** or **"Sign Up"**
3. Fill in your information:
   - Email address
   - Password
   - Account name (e.g., "Your Name - Agent Workshop")
4. Click **"Create Account"**

**No credit card required!**

### Step 2: Verify Email

1. Check your email for verification message
2. Click the verification link
3. Complete any additional profile questions

---

## Part 2: Create Development Store

### Step 1: Access Partner Dashboard

1. Log in to: https://partners.shopify.com/
2. Navigate to **"Stores"** in left sidebar
3. Click **"Add store"** button

### Step 2: Create Store

1. Select **"Development store"**
2. Choose **"Create a store to test and build"**
3. Fill in store details:
   - **Store name:** `agent-workshop-yourname` (must be unique)
   - **Store URL:** Will auto-generate as `agent-workshop-yourname.myshopify.com`
   - **Password:** Your choice (save it!)
   - **Store purpose:** Development
   - **Store type:** Choose appropriate option
4. Click **"Save"**

**Wait 30-60 seconds** for store creation.

### Step 3: Access Your Store

Once created, you'll see your store in the Partners dashboard.

- **Admin URL:** `https://agent-workshop-yourname.myshopify.com/admin`
- **Storefront URL:** `https://agent-workshop-yourname.myshopify.com`

---

## Part 3: Create Custom App for API Access

Shopify requires a "custom app" to generate API credentials.

### Step 1: Enable Custom App Development

1. In your store admin, go to **Settings** (bottom left)
2. Click **"Apps and sales channels"**
3. Click **"Develop apps"** tab
4. If prompted, click **"Allow custom app development"**
5. Read the notice and click **"Allow custom app development"** again

### Step 2: Create Custom App

1. Click **"Create an app"**
2. **App name:** "Luna Agent API"
3. **App developer:** Your email
4. Click **"Create app"**

### Step 3: Configure API Scopes

1. Click **"Configure Admin API scopes"**
2. Scroll down to find and check these permissions:
   - ✅ `read_products`
   - ✅ `write_products`
   - ✅ `read_product_listings` (optional but helpful)
   - ✅ `write_product_listings` (optional but helpful)

3. Click **"Save"** at the top right

### Step 4: Install the App

1. Click **"API credentials"** tab
2. Click **"Install app"** button
3. Confirm by clicking **"Install"**

### Step 5: Get Your Access Token

**Critical step - you can only see this once!**

1. On the API credentials page, find **"Admin API access token"**
2. Click **"Reveal token once"**
3. **Copy the token immediately** - it starts with `shpat_`
4. Save it securely (you'll put it in your `.env` file)

**Important:** You cannot see this token again! If you lose it, you'll need to:
- Uninstall the app
- Create a new app
- Get a new token

---

## Part 4: Configure Agent Street Fair

### Get Your Configuration Values

You now have everything you need:

1. **SHOPIFY_STORE_URL:** `agent-workshop-yourname.myshopify.com`
   - Just the domain, not the full URL
   - No `https://`
   - No `/admin`

2. **SHOPIFY_ACCESS_TOKEN:** `shpat_...` (the token you just copied)

3. **SHOPIFY_API_VERSION:** `2024-01` (use default in `.env.example`)

### Add to `.env` File

1. Open your `.env` file in the project
2. Update these lines:

```env
SHOPIFY_STORE_URL=agent-workshop-yourname.myshopify.com
SHOPIFY_ACCESS_TOKEN=shpat_your_actual_token_here
SHOPIFY_API_VERSION=2024-01
```

3. Save the file

---

## Verification

### Test Your Connection

```bash
python verify_setup.py
```

Look for:
```
Checking Shopify API:
✅ Shopify API connection successful (Store: Agent Workshop YourName)
```

### Alternative Test

Run the Shopify creator directly:

```bash
python -m src.tools.shopify_creator
```

Expected output:
```
✅ ShopifyCreator initialized successfully
   Store: agent-workshop-yourname.myshopify.com
   API Version: 2024-01

📦 Found 0 products in store
```

---

## Understanding Your Development Store

### What You Can Do

- ✅ Create unlimited products
- ✅ Test all Shopify features
- ✅ Use for development/learning
- ✅ Access admin dashboard
- ✅ Keep active indefinitely (with occasional use)

### Limitations

- ❌ Cannot process real payments
- ❌ Cannot use custom domain
- ❌ Has "Development Store" watermark
- ❌ Some advanced features limited
- ⚠️ Inactive stores may be deleted after 60+ days

**For this workshop, these limitations don't matter!**

---

## Troubleshooting

### "App not found" or "Access denied"

**Cause:** App not properly installed or permissions missing

**Solution:**
1. Go to Settings → Apps and sales channels → Develop apps
2. Find "Luna Agent API"
3. Check it's installed
4. Verify API scopes include `read_products` and `write_products`

### "401 Unauthorized" when testing

**Causes:**
- Incorrect access token
- Token not copied completely
- Extra spaces in `.env` file

**Solutions:**
1. Double-check token in `.env` (should start with `shpat_`)
2. No quotes around the token in `.env`
3. Regenerate token if unsure:
   - Uninstall app
   - Create new app
   - Get new token

### "Store not found"

**Cause:** Incorrect store URL

**Solutions:**
1. Check SHOPIFY_STORE_URL in `.env`
2. Should be: `yourstore.myshopify.com`
3. No `https://`
4. No `/admin`
5. No trailing slash

### Cannot create custom app

**Cause:** Custom app development not enabled

**Solution:**
1. Settings → Apps and sales channels
2. Develop apps tab
3. Enable custom app development
4. Try again

---

## Security Best Practices

### Protect Your Credentials

1. **Never commit `.env` to git**
   - Already in `.gitignore`
   - Double-check before commits

2. **Don't share access tokens**
   - Treat like passwords
   - Don't post in Slack/Discord
   - Don't include in screenshots

3. **Rotate tokens if compromised**
   - Uninstall and reinstall app
   - Get new token
   - Update `.env`

4. **Use minimal permissions**
   - Only `read_products` and `write_products`
   - Don't grant unnecessary scopes

---

## Workshop Tips

### Before Session 1

- ✅ Complete all setup steps
- ✅ Verify connection works
- ✅ Familiarize yourself with Shopify admin
- ✅ Browse the Products section

### Before Session 2

- ✅ Run `python pre_demo_checklist.py`
- ✅ Verify you can create products manually
- ✅ Clear out any test products if desired

### During Workshop

- Keep Shopify admin open in a browser tab
- You'll review Luna's draft listings there
- Can manually edit/publish from admin

---

## Additional Resources

- **Shopify Partners Docs:** https://shopify.dev/docs/apps/tools/development-stores
- **Admin API Reference:** https://shopify.dev/docs/api/admin-rest
- **Product API:** https://shopify.dev/docs/api/admin-rest/2024-01/resources/product

---

## Quick Reference

```env
# Your .env should look like this:
SHOPIFY_STORE_URL=agent-workshop-yourname.myshopify.com
SHOPIFY_ACCESS_TOKEN=shpat_a1b2c3d4e5f6g7h8i9j0...
SHOPIFY_API_VERSION=2024-01
```

**Store Admin:** https://agent-workshop-yourname.myshopify.com/admin

**API Scopes Needed:**
- `read_products`
- `write_products`

---

**Setup complete?** Return to [setup_guide.md](setup_guide.md) and run verification!
