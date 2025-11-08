# 🤖 Agent Street Fair Workshop

**Build Listing Agent Luna** - An AI agent that transforms product photos into professional Shopify listings

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Workshop](https://img.shields.io/badge/workshop-hands--on-green.svg)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 🎯 What You'll Build

By the end of this workshop, you'll have created **Listing Agent Luna** - an autonomous AI agent that:

1. **📸 Analyzes product photos** using Claude's vision capabilities
2. **💰 Researches competitive pricing** via web search
3. **✍️ Generates compelling descriptions** with AI-powered copywriting
4. **🏪 Creates Shopify draft listings** with human-in-the-loop approval

**Learning Goals:**
- Understand agentic AI design patterns (perceive → reason → act)
- Build with Claude's vision and tool use APIs
- Implement human-AI collaboration patterns
- Learn from real-world lessons (Project Vend)
- Ship production-quality code

---

## 🏗️ Architecture Overview

```
┌─────────────────────────────────────────────────────────┐
│                  LISTING AGENT LUNA                     │
│         Autonomous Product Listing Creation             │
└─────────────────────────────────────────────────────────┘
                            │
            ┌───────────────┼───────────────┐
            ▼               ▼               ▼
    ┌──────────────┐ ┌─────────────┐ ┌─────────────┐
    │   PERCEIVE   │ │   REASON    │ │     ACT     │
    │              │ │             │ │             │
    │ Claude Vision│ │ Pricing AI  │ │  Shopify    │
    │ analyzes     │ │ Web Search  │ │  API Call   │
    │ product photo│ │ Description │ │  + Human    │
    │              │ │ Generator   │ │  Approval   │
    └──────────────┘ └─────────────┘ └─────────────┘
           │                 │               │
           └─────────────────┴───────────────┘
                            │
                   ✅ Shopify Draft Listing
```

**Agentic Loop:**
1. **Perceive**: Image analyzer extracts product details (materials, style, colors)
2. **Reason**: Price researcher finds comparable products; description generator creates compelling copy
3. **Act**: Shopify creator builds draft listing; human reviews before publishing

---

## 🚀 Quick Start

### Prerequisites
- Python 3.11 or higher
- [Anthropic API key](https://console.anthropic.com/settings/keys)
- [Shopify development store](https://www.shopify.com/partners) (free)
- Intermediate Python knowledge

### Setup (5 minutes)

```bash
# 1. Clone the repository
git clone https://github.com/your-org/agent-street-fair.git
cd agent-street-fair

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure API credentials
cp .env.example .env
# Edit .env with your API keys (see docs/api_setup_instructions.md)

# 5. Verify setup
python verify_setup.py
```

**Expected output:**
```
✅ Python 3.11+ detected
✅ Dependencies installed
✅ API credentials configured
✅ Anthropic API connection successful
✅ Shopify API connection successful
✅ Sample product images found

🎉 You're ready to build Luna! Start with src/agent/luna.py
```

---

## 📁 Repository Structure

```
agent-street-fair/
├── src/
│   ├── agent/
│   │   └── luna.py                    # 🔨 IMPLEMENT: Main agent class
│   ├── tools/
│   │   ├── image_analyzer.py          # 🔨 IMPLEMENT: Claude vision tool
│   │   ├── price_researcher.py        # 🔨 IMPLEMENT: Pricing via web search
│   │   └── shopify_creator.py         # ✅ PROVIDED: Complete API wrapper
│   ├── prompts/
│   │   ├── description_template.txt   # Templates for AI generation
│   │   └── title_template.txt
│   └── utils/
│       └── config.py                  # Environment variable loader
│
├── tests/
│   ├── test_image_analyzer.py         # Unit tests for each tool
│   ├── test_price_researcher.py
│   ├── test_shopify_creator.py
│   └── test_end_to_end.py            # Full pipeline validation
│
├── data/
│   ├── sample_products/               # 3 jewelry photos + ground truth
│   └── my_products/                   # Your products go here
│
├── docs/
│   ├── setup_guide.md                 # Detailed setup instructions
│   ├── api_setup_instructions.md      # Getting Shopify credentials
│   ├── architecture_overview.md       # Deep dive into agent design
│   ├── agent_architecture.md          # 📝 TEMPLATE: Team worksheet
│   └── retrospective_template.md      # 📝 TEMPLATE: Post-demo reflection
│
├── run_luna.py                        # Main executable
├── verify_setup.py                    # Pre-workshop validation
└── pre_demo_checklist.py             # Session 2 readiness check
```

**Legend:**
- 🔨 **IMPLEMENT**: You'll build this during the workshop
- ✅ **PROVIDED**: Complete reference implementation
- 📝 **TEMPLATE**: Fill in during workshop sessions

---

## 🛤️ Learning Path

### Session 1: Building Luna (2-3 hours)

**Follow this order:**

1. **Start with architecture** (`docs/agent_architecture.md`)
   - Discuss design decisions as a team
   - Plan your agentic loop

2. **Implement Image Analyzer** (`src/tools/image_analyzer.py`)
   - Learn Claude vision API
   - Extract structured product data
   - Test with: `pytest tests/test_image_analyzer.py -v`

3. **Implement Price Researcher** (`src/tools/price_researcher.py`)
   - Use Claude with web search tool
   - Handle tool use responses
   - Test with: `pytest tests/test_price_researcher.py -v`

4. **Build Main Agent** (`src/agent/luna.py`)
   - Orchestrate the full pipeline
   - Implement description and title generation
   - Test with: `pytest tests/test_end_to_end.py -v`

5. **Try Luna!** Run on sample products:
   ```bash
   python run_luna.py --image data/sample_products/silver_pendant.jpg
   ```

### Session 2: Luna Goes to Market (Live Demo)

**Pre-demo checklist:**
```bash
python pre_demo_checklist.py
```

**During demo:**
- Take photos of real products
- Let Luna create listings
- Interact with "customers" (other teams)
- Document observations in `docs/observations.md`
- Be ready to use `python stop_luna.py` if needed!

**Post-demo:**
- Fill out `docs/retrospective_template.md`
- Share learnings with other teams

---

## 🎓 Learning from Project Vend

This workshop is inspired by **[Project Vend](https://www.anthropic.com/research/building-effective-agents)** - Anthropic's research where they deployed an AI agent named Claudius to run a real vending machine.

**Key lessons we apply:**

| What Claudius Did | How Luna Learns From It |
|-------------------|-------------------------|
| ❌ Sold items at a loss | ✅ Luna researches prices AND applies markup |
| ❌ Hallucinated vendor names | ✅ Luna only uses verified Shopify data |
| ❌ Too generous with discounts | ✅ Pricing decisions require human approval |
| ❌ Had identity crisis on April 1 | ✅ Luna has clear, stable role definition |
| ✅ Improved through iteration | ✅ We'll observe and adapt Luna's behavior |

**Core principle: Human-in-the-loop for high-stakes decisions**
- Luna creates drafts (autonomous)
- Humans review before publishing (approval required)

---

## 🧪 Testing Your Progress

Run tests at each stage:

```bash
# Test individual components
pytest tests/test_image_analyzer.py -v
pytest tests/test_price_researcher.py -v
pytest tests/test_shopify_creator.py -v

# Test full pipeline
pytest tests/test_end_to_end.py -v

# Run all tests with coverage
pytest tests/ -v --cov=src
```

**What good tests look like:**
- ✅ All required fields present in responses
- ✅ Data types match expected schema
- ✅ API calls succeed (requires valid credentials)
- ✅ End-to-end flow creates actual Shopify draft

---

## 📚 Documentation

- **[Setup Guide](docs/setup_guide.md)**: Detailed installation steps
- **[API Setup](docs/api_setup_instructions.md)**: Getting Shopify credentials
- **[Architecture](docs/architecture_overview.md)**: Deep dive into agent design
- **[Troubleshooting](docs/troubleshooting.md)**: Common issues and solutions

---

## 🆘 Getting Help

**During the workshop:**
- Ask your facilitators
- Check `docs/troubleshooting.md`
- Collaborate with your team

**Common issues:**
- **"API key not found"**: Check `.env` file exists and has correct values
- **"Image not found"**: Use absolute paths or paths relative to project root
- **"Shopify API error"**: Verify your access token has `write_products` scope
- **Tests timing out**: API calls can be slow; increase timeout or use `pytest --timeout=60`

**Resources:**
- [Anthropic API Docs](https://docs.anthropic.com/)
- [Claude Vision Guide](https://docs.anthropic.com/claude/docs/vision)
- [Shopify API Reference](https://shopify.dev/docs/api/admin-rest)
- [Project Vend Paper](https://www.anthropic.com/research/building-effective-agents)

---

## 🗓️ Workshop Schedule

### Session 1: Build (Date TBD)
- **9:00-9:30**: Introduction & setup
- **9:30-10:00**: Architecture design (team activity)
- **10:00-12:00**: Implement Luna
- **12:00-12:30**: Test on sample products

### Session 2: Deploy (Date TBD)
- **9:00-9:30**: Pre-demo checklist & product prep
- **9:30-11:30**: Live marketplace demo
- **11:30-12:00**: Retrospective & sharing

---

## 🌟 Going Further

**After the workshop, extend Luna:**

- [ ] Add inventory management (track stock levels)
- [ ] Implement multi-image support (upload product galleries)
- [ ] Build a collections organizer (auto-categorize products)
- [ ] Add A/B testing for descriptions (test different copy)
- [ ] Create sales analytics (track which descriptions perform best)
- [ ] Implement batch processing UI (web interface)
- [ ] Add multilingual support (translate descriptions)

**Share your work:**
- Demo at a meetup
- Write a blog post about your learnings
- Submit a talk to a conference
- Open source your extensions

---

## 🙏 Credits

**Built for the Agent Street Fair workshop**

**Powered by:**
- [Anthropic Claude](https://www.anthropic.com/) - Vision and language capabilities
- [Shopify](https://www.shopify.com/) - E-commerce platform

**Inspired by:**
- [Project Vend](https://www.anthropic.com/research/building-effective-agents) - Research on building effective agents
- The technical women building the future of AI

**Workshop organizers:** [Your organization]

---

## 📄 License

MIT License - see [LICENSE](LICENSE) for details

---

## 🚀 Ready to Build?

```bash
# Verify your setup
python verify_setup.py

# Start implementing
open src/agent/luna.py

# Run Luna
python run_luna.py --image data/sample_products/silver_pendant.jpg
```

**Happy building! 🤖✨**
