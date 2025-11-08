# Agent Architecture Design Worksheet

**Team Name:** _______________

**Team Members:** _______________

**Date:** _______________

---

## 1. Agent Decision Flow

Map out Luna's decision-making process:

```
┌─────────────────────────────────────────────────┐
│          LISTING AGENT LUNA                     │
│                                                 │
│  Mission: Create Shopify listings from photos  │
└─────────────────────────────────────────────────┘
                      ↓
         ┌────────────────────────┐
         │   1. PERCEIVE          │
         │   Input: Product photo │
         │   Output: ?????        │  ← YOUR TEAM FILLS THIS
         └────────────────────────┘
                      ↓
         ┌────────────────────────┐
         │   2. REASON            │
         │   Decisions needed:    │
         │   - ?????              │  ← YOUR TEAM FILLS THIS
         │   - ?????              │
         │   - ?????              │
         └────────────────────────┘
                      ↓
         ┌────────────────────────┐
         │   3. ACT               │
         │   Actions:             │
         │   - ?????              │  ← YOUR TEAM FILLS THIS
         │   - ?????              │
         └────────────────────────┘
```

**Our team's perception step extracts:**

- _______________
- _______________
- _______________

**Our team's reasoning step decides:**

- _______________
- _______________
- _______________

**Our team's action step performs:**

- _______________
- _______________

---

## 2. Tools Inventory

Check all tools Luna needs and prioritize them:

| Tool | Essential? | Why? |
|------|------------|------|
| ☐ Image analysis tool (Claude vision) | ☐ Yes ☐ No | _______________  |
| ☐ Web search (for pricing research) | ☐ Yes ☐ No | _______________ |
| ☐ Shopify product creator | ☐ Yes ☐ No | _______________ |
| ☐ Human approval checker | ☐ Yes ☐ No | _______________ |
| ☐ Description generator | ☐ Yes ☐ No | _______________ |
| ☐ Other: _______________ | ☐ Yes ☐ No | _______________ |

**Most critical tool for our use case:** _______________

**Why?** _______________

**Least critical tool:** _______________

**Why could we skip it?** _______________

---

## 3. Autonomy vs. Human Approval

For each decision Luna makes, determine the appropriate level of autonomy:

| Decision | Always Autonomous | Sometimes Autonomous | Never Autonomous | Our Reasoning |
|----------|-------------------|----------------------|------------------|---------------|
| Analyzing product images | ☐ | ☐ | ☐ | _______________ |
| Generating product descriptions | ☐ | ☐ | ☐ | _______________ |
| Setting prices | ☐ | ☐ | ☐ | _______________ |
| Publishing listings | ☐ | ☐ | ☐ | _______________ |
| Choosing product categories | ☐ | ☐ | ☐ | _______________ |
| Uploading images | ☐ | ☐ | ☐ | _______________ |
| Writing product titles | ☐ | ☐ | ☐ | _______________ |

**Our philosophy on pricing autonomy:**

_______________
_______________
_______________

**Why we chose this approach:**

_______________
_______________

**Our philosophy on publishing autonomy:**

_______________
_______________
_______________

**Why we chose this approach:**

_______________
_______________

---

## 4. Learning from Project Vend

Review: https://www.anthropic.com/research/building-effective-agents

### Claudius's Biggest Failures:

1. _______________
2. _______________
3. _______________

### How Luna Will Avoid These:

| Claudius Failure | Our Prevention Strategy |
|------------------|------------------------|
| Hallucinated vendor names | _______________ |
| Sold items at a loss | _______________ |
| Gave away too many discounts | _______________ |
| Had an identity crisis | _______________ |
| _______________ | _______________ |

**The most important lesson we learned from Project Vend:**

_______________
_______________
_______________

---

## 5. Edge Cases & Failure Modes

**What could go wrong with Luna? How will we handle it?**

| Potential Failure | Likelihood (1-5) | Impact (1-5) | Mitigation Strategy |
|-------------------|------------------|--------------|---------------------|
| Prices too high/low | ___ | ___ | _______________ |
| Descriptions too generic | ___ | ___ | _______________ |
| Wrong product category | ___ | ___ | _______________ |
| Image analysis fails | ___ | ___ | _______________ |
| Shopify API error | ___ | ___ | _______________ |
| Web search returns no results | ___ | ___ | _______________ |
| _______________ | ___ | ___ | _______________ |

**Our "kill switch" strategy:**

_______________
_______________

**When we would use it:**

_______________

**Our graceful degradation plan (if a tool fails):**

1. If image analysis fails: _______________
2. If price research fails: _______________
3. If Shopify API fails: _______________

---

## 6. Success Metrics

**How will we know Luna is working well?**

### Quantitative Metrics:

- [ ] Time per listing: _____ seconds (target)
- [ ] Pricing accuracy: within _____% of market rate
- [ ] Description quality score: _____/10 from manual review
- [ ] Human approval rate: _____% of drafts published without edits
- [ ] API cost per listing: $_____ (budget)
- [ ] Success rate: _____% listings created without errors

### Qualitative Metrics:

- [ ] Description tone: _______________ (e.g., "authentic", "professional")
- [ ] Title effectiveness: _______________ (e.g., "SEO-friendly", "clear")
- [ ] Overall satisfaction: _______________ (how does it feel to use?)

**Our definition of success for Session 2:**

_______________
_______________
_______________

**Red flags that would indicate failure:**

- _______________
- _______________
- _______________

---

## 7. Pricing Strategy Deep Dive

**How should Luna determine prices?**

### Our Pricing Formula:

Base price = _______________

Markup = _______________

Final price = _______________

**Factors to consider:**

| Factor | Weight | How It Affects Price |
|--------|--------|----------------------|
| Materials (silver vs brass) | ___ | _______________ |
| Craftsmanship (handmade) | ___ | _______________ |
| Market comparables | ___ | _______________ |
| Size | ___ | _______________ |
| _______________ | ___ | _______________ |

**Price range we're targeting:**

- Low-end items: $_____
- Mid-range items: $_____
- High-end items: $_____

**How we'll validate pricing is reasonable:**

_______________
_______________

---

## 8. Prompt Engineering Strategy

**How will we structure prompts for best results?**

### For Image Analysis:

**Key instructions we'll include:**

1. _______________
2. _______________
3. _______________

**Output format we'll request:**

_______________

### For Description Generation:

**Tone we're aiming for:**

_______________

**Length target:**

_______________

**Key elements to always include:**

1. _______________
2. _______________
3. _______________

**Clichés to avoid:**

1. _______________
2. _______________

### For Price Research:

**Search strategy:**

_______________

**How we'll synthesize multiple sources:**

_______________

---

## 9. Human-AI Collaboration Plan

**How will humans and Luna work together?**

### Division of Labor:

| Task | Luna (Autonomous) | Human (Approval) | Collaborative |
|------|-------------------|------------------|---------------|
| Photo capture | ☐ | ☐ | ☐ |
| Product analysis | ☐ | ☐ | ☐ |
| Price research | ☐ | ☐ | ☐ |
| Price setting | ☐ | ☐ | ☐ |
| Description writing | ☐ | ☐ | ☐ |
| Title creation | ☐ | ☐ | ☐ |
| Publishing decision | ☐ | ☐ | ☐ |

**Our ideal workflow:**

1. _______________
2. _______________
3. _______________
4. _______________

**How we'll handle disagreements with Luna's choices:**

_______________
_______________

---

## 10. Testing Plan

**How will we validate Luna works correctly?**

### Before Session 2:

- [ ] _______________
- [ ] _______________
- [ ] _______________

### During Session 2:

- [ ] _______________
- [ ] _______________
- [ ] _______________

### Success Criteria for Each Component:

**Image Analysis:**
- [ ] _______________
- [ ] _______________

**Price Research:**
- [ ] _______________
- [ ] _______________

**Description Generation:**
- [ ] _______________
- [ ] _______________

**End-to-End:**
- [ ] _______________
- [ ] _______________

---

## Team Signatures

We have reviewed this architecture and agree on the design:

**Team Member 1:** _______________ Date: _______________

**Team Member 2:** _______________ Date: _______________

**Team Member 3:** _______________ Date: _______________

**Team Member 4:** _______________ Date: _______________

---

## Post-Implementation Notes

*(Fill this out after building Luna)*

**What worked as planned:**

_______________
_______________

**What we changed during implementation:**

_______________
_______________

**What surprised us:**

_______________
_______________

**If we could redesign from scratch:**

_______________
_______________
