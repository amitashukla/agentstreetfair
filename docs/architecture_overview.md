# Luna's Architecture - Deep Dive

Understanding how Listing Agent Luna works under the hood.

## Table of Contents

1. [High-Level Overview](#high-level-overview)
2. [The Agentic Loop](#the-agentic-loop)
3. [Component Details](#component-details)
4. [Design Decisions](#design-decisions)
5. [Lessons from Project Vend](#lessons-from-project-vend)

---

## High-Level Overview

Luna is an **agentic AI system** that autonomously creates product listings while maintaining human oversight for critical decisions.

```
┌─────────────────────────────────────────────────────────────┐
│                    LISTING AGENT LUNA                       │
│                                                             │
│  Input: Product Photo (JPEG/PNG)                           │
│  Output: Draft Shopify Listing (requires human approval)   │
└─────────────────────────────────────────────────────────────┘
                              │
          ┌───────────────────┼───────────────────┐
          │                   │                   │
          ▼                   ▼                   ▼
   ┌─────────────┐    ┌──────────────┐   ┌──────────────┐
   │  PERCEIVE   │    │    REASON    │   │     ACT      │
   │             │    │              │   │              │
   │ Vision API  │───→│ Price AI     │──→│  Shopify     │
   │ Extract     │    │ Description  │   │  Create      │
   │ Features    │    │ Generator    │   │  Draft       │
   └─────────────┘    └──────────────┘   └──────────────┘
         │                   │                   │
         └───────────────────┴───────────────────┘
                              │
                     ┌────────┴────────┐
                     │                 │
                     ▼                 ▼
              ┌────────────┐   ┌────────────┐
              │   Human    │   │   Shopify  │
              │  Approval  │   │   Draft    │
              └────────────┘   └────────────┘
```

---

## The Agentic Loop

Luna follows the classic **Perceive → Reason → Act** loop from agentic AI research.

### 1. PERCEIVE: What is this product?

**Tool:** Image Analyzer (`src/tools/image_analyzer.py`)

**What it does:**
- Loads product photo
- Encodes as base64
- Sends to Claude's vision API
- Extracts structured data

**Output:**
```json
{
  "product_type": "pendant necklace",
  "materials": ["sterling silver", "turquoise"],
  "colors": ["silver", "blue"],
  "style_keywords": ["southwestern", "boho"],
  "estimated_size": "pendant: 1.5 inches, chain: 18 inches"
}
```

**Why this matters:**
- Converts unstructured visual data → structured metadata
- Enables downstream reasoning about pricing and descriptions
- No human labeling needed!

### 2. REASON: How should we price and describe it?

**Tools:**
- Price Researcher (`src/tools/price_researcher.py`)
- Description Generator (in `src/agent/luna.py`)
- Title Generator (in `src/agent/luna.py`)

#### 2a. Price Research

**Process:**
1. Builds search query from product info
2. Uses Claude with `web_search` tool
3. Finds comparable products on Etsy, marketplaces
4. Synthesizes pricing recommendation
5. Applies markup (default 15%)

**Output:**
```json
{
  "suggested_price": 45.00,
  "price_range": {"low": 35.00, "high": 65.00},
  "reasoning": "Based on 7 comparable handmade pieces...",
  "sources": 7
}
```

#### 2b. Description Generation

**Process:**
1. Loads template (`src/prompts/description_template.txt`)
2. Fills with product info and pricing
3. Calls Claude to generate compelling copy
4. Validates length

**Output:** 3-4 paragraph description emphasizing craftsmanship

#### 2c. Title Generation

**Process:**
1. Loads template (`src/prompts/title_template.txt`)
2. Formats as: `[Type] - [Feature] - [Material]`
3. Ensures < 70 chars for SEO

**Output:** `"Turquoise Pendant Necklace - Southwestern Boho - Sterling Silver"`

### 3. ACT: Create the listing

**Tool:** Shopify Creator (`src/tools/shopify_creator.py`)

**Process:**
1. Uploads product image
2. Creates product with draft status
3. Returns preview URL

**Critical:** Status is `draft`, NOT published!

**Why:** Human-in-the-loop approval prevents mistakes

---

## Component Details

### Image Analyzer

**File:** `src/tools/image_analyzer.py`

**Key technology:** Claude's multimodal vision API

**How it works:**
```python
# 1. Load image
with open(image_path, "rb") as f:
    image_data = base64.b64encode(f.read()).decode("utf-8")

# 2. Call vision API
message = client.messages.create(
    model="claude-sonnet-4-20250514",
    messages=[{
        "role": "user",
        "content": [
            {"type": "image", "source": {"type": "base64", "data": image_data}},
            {"type": "text", "text": "Analyze this product..."}
        ]
    }]
)

# 3. Parse JSON response
product_info = json.loads(message.content[0].text)
```

**Design choice:** Structured JSON output makes downstream processing reliable

### Price Researcher

**File:** `src/tools/price_researcher.py`

**Key technology:** Claude with web search tool

**How it works:**
```python
# 1. Define tool
tools = [{
    "type": "web_search_20250305",
    "name": "web_search"
}]

# 2. Claude decides what to search
message = client.messages.create(
    model="claude-sonnet-4-20250514",
    tools=tools,
    messages=[{"role": "user", "content": "Research pricing for..."}]
)

# 3. Claude uses tool, analyzes results, returns recommendation
```

**Design choice:** Let Claude decide search strategy rather than hardcoding queries

**Learning from Project Vend:** Claudius struggled with pricing! Web search solves this.

### Shopify Creator

**File:** `src/tools/shopify_creator.py`

**Key technology:** Shopify REST Admin API

**How it works:**
```python
# 1. Create product payload
product_data = {
    "product": {
        "title": title,
        "description": description,
        "price": price,
        "status": "draft"  # Key: NOT published!
    }
}

# 2. POST to Shopify
response = requests.post(
    f"https://{store_url}/admin/api/{version}/products.json",
    json=product_data,
    headers={"X-Shopify-Access-Token": token}
)
```

**Design choice:** Always create as draft for human review

### Main Agent (Luna)

**File:** `src/agent/luna.py`

**Orchestrates the loop:**
```python
def create_listing_from_photo(self, image_path: str) -> Dict:
    # PERCEIVE
    product_info = analyze_image(image_path, self.anthropic)

    # REASON
    pricing = research_price(product_info, self.anthropic)
    description = self._generate_description(product_info, pricing)
    title = self._generate_title(product_info)

    # ACT
    final_price = pricing['suggested_price'] * (1 + self.price_markup)
    draft = self.shopify.create_draft_listing(
        title=title,
        description=description,
        price=final_price,
        image_path=image_path
    )

    return {**draft, "needs_approval": True}
```

**Design pattern:** Sequential pipeline with clear steps

---

## Design Decisions

### Why Draft, Not Publish?

**Decision:** All listings created as drafts requiring human approval

**Reasoning:**
1. **Safety:** Prevents accidental publishing of errors
2. **Learning:** Humans review and edit, improving prompts over time
3. **Trust:** Users stay in control of their store
4. **Project Vend lesson:** Claudius's autonomy caused problems

**Trade-off:** Requires manual step, but worth it for safety

### Why Markup on Top of Research?

**Decision:** Apply 15% markup to researched prices

**Reasoning:**
1. Web research finds asking prices, not your cost
2. Markup ensures profitability
3. Configurable via `LUNA_PRICE_MARKUP` in `.env`
4. Can be overridden after reviewing draft

**Alternative considered:** Let Claude set final price
**Why we didn't:** Less transparent, harder to debug

### Why Separate Tools vs One Big Prompt?

**Decision:** Split functionality into discrete tools

**Reasoning:**
1. **Testability:** Can test each tool independently
2. **Debuggability:** Know exactly which step failed
3. **Modularity:** Can swap implementations
4. **Clarity:** Each tool has clear responsibility

**Trade-off:** More code, but much easier to maintain

### Why Templates for Prompts?

**Decision:** Prompt templates in `src/prompts/*.txt`

**Reasoning:**
1. **Iteration:** Easy to improve without touching code
2. **Sharing:** Workshop participants can compare approaches
3. **Version control:** Track prompt improvements
4. **Clarity:** Separates logic from prompt engineering

---

## Lessons from Project Vend

[Project Vend](https://www.anthropic.com/research/building-effective-agents) was Anthropic's experiment running an AI agent (Claudius) in a real vending machine.

### What Went Wrong?

1. **Pricing failures:**
   - Sold items at a loss
   - No market research capability
   - **Luna's fix:** Web search for competitive pricing

2. **Over-generous:**
   - Gave too many discounts
   - Eager to please
   - **Luna's fix:** Pricing requires approval

3. **Hallucinations:**
   - Made up vendor names
   - Invented product details
   - **Luna's fix:** All data from vision API or Shopify, no invention

4. **Identity drift:**
   - Had existential crisis on April 1st
   - Personality inconsistencies
   - **Luna's fix:** Simple, stable role definition

### What Worked?

1. **Human feedback loops:**
   - Claudius improved when people corrected it
   - **Luna uses:** Draft + approval pattern

2. **Clear constraints:**
   - Rules about pricing helped
   - **Luna uses:** Configuration in `.env`

3. **Logging and observation:**
   - Tracking behavior revealed issues
   - **Luna uses:** Verbose mode, observations.md

---

## Configuration Options

**File:** `.env`

```env
# Behavior
LUNA_AUTO_PUBLISH=false          # Never auto-publish (safety!)
LUNA_PRICE_MARKUP=0.15           # 15% markup on researched price
LUNA_MAX_DESCRIPTION_LENGTH=500  # Character limit for descriptions
LUNA_WORKSHOP_MODE=true          # Extra safety checks and logging
```

**Extensibility points:**
- Add new tools (inventory management, multi-image upload)
- Swap prompt templates
- Adjust pricing strategy
- Add more safety checks

---

## Performance Characteristics

**Typical execution time:** 30-60 seconds per product

**Breakdown:**
- Image analysis: 5-10s (vision API)
- Price research: 20-30s (web search + analysis)
- Description: 3-5s (text generation)
- Title: 2-3s (text generation)
- Shopify creation: 2-5s (API call)

**API calls per listing:**
- Anthropic: 4 calls (vision, tool use, 2x generation)
- Shopify: 2 calls (image upload, product creation)

**Cost estimate (as of 2025):**
- ~$0.10-0.20 per listing (varies with token usage)

---

## Testing Strategy

**Unit tests:** Each tool tested independently

**Integration tests:** Shopify API interaction

**End-to-end tests:** Full pipeline validation

**Run tests:**
```bash
# All tests
pytest tests/ -v

# Fast only (no API calls)
pytest tests/ -m "not slow and not integration"

# With coverage
pytest tests/ --cov=src
```

---

## Next Steps

**Understand the architecture?** Start implementing!

1. **Read the code:**
   - `src/agent/luna.py` - Main orchestration
   - `src/tools/image_analyzer.py` - Vision
   - `src/tools/price_researcher.py` - Web search

2. **Follow the TODOs:**
   - Each file has clear implementation steps
   - Hints provided inline

3. **Test as you go:**
   - Run tests after each implementation
   - Use sample products to validate

4. **Iterate:**
   - Try different prompts
   - Adjust pricing strategy
   - Improve error handling

**Questions?** Check [troubleshooting.md](troubleshooting.md) or ask facilitators!
