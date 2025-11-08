"""
Price Researcher - Competitive Pricing via Web Search

This tool uses Claude with web search to research comparable products
and suggest competitive pricing. Demonstrates tool use in agentic systems.

Learning Goals:
- Use Claude with extended tools (web search)
- Handle tool use in API responses
- Synthesize information from multiple sources
- Make data-driven pricing recommendations

This is a key lesson from Project Vend: Claudius struggled with pricing
because it didn't have good market data. Luna will do better!
"""

import json
from typing import Dict
import anthropic


def research_price(
    product_info: Dict,
    anthropic_client: anthropic.Anthropic
) -> Dict:
    """
    Research competitive pricing for a product using web search.

    This function demonstrates agentic tool use: Claude decides what to search for,
    executes the search, and synthesizes results into a pricing recommendation.

    Why web search for pricing?
    - Real-time market data beats static assumptions
    - Prevents pricing too high (no sales) or too low (lost profit)
    - Learned from Project Vend: Claudius sold items at a loss!

    TODO: Implement this function during Session 1

    Strategy:
    1. Construct a search query from product_info
    2. Use Claude with web_search tool to find comparable products
    3. Handle tool use response (Claude will request the search)
    4. Let Claude analyze search results
    5. Extract structured pricing recommendation
    6. Validate and return results

    Args:
        product_info: Dict from analyze_image() with keys:
            - product_type: Type of product
            - materials: List of materials
            - style_keywords: Style descriptors
        anthropic_client: Initialized Anthropic client

    Returns:
        Dict with keys:
            - suggested_price: Recommended price (float)
            - price_range: {"low": float, "high": float} for context
            - reasoning: Explanation of pricing (string)
            - sources: Number of sources considered (int)

    Raises:
        anthropic.APIError: If API call fails
        ValueError: If response format is invalid

    Example return value:
        {
            "suggested_price": 45.00,
            "price_range": {"low": 35.00, "high": 65.00},
            "reasoning": "Comparable handmade silver turquoise pendants on Etsy range $35-$65. Suggested $45 positions competitively in mid-range.",
            "sources": 5
        }

    Example usage:
        >>> product_info = {
        ...     "product_type": "pendant necklace",
        ...     "materials": ["sterling silver", "turquoise"],
        ...     "style_keywords": ["southwestern", "boho"]
        ... }
        >>> pricing = research_price(product_info, client)
        >>> print(f"Suggested price: ${pricing['suggested_price']}")
    """

    # TODO: Implement pricing research

    # Step 1: Build search query from product info
    # HINT: Combine product type, top materials, and add "price" or "buy"
    # search_terms = [
    #     product_info['product_type'],
    #     product_info['materials'][0] if product_info['materials'] else '',
    #     product_info['materials'][1] if len(product_info['materials']) > 1 else '',
    #     'handmade',
    #     'price'
    # ]
    # search_query = ' '.join([t for t in search_terms if t])

    # Step 2: Construct prompt for Claude with tool use
    # We want Claude to:
    # - Search for comparable products
    # - Analyze the results
    # - Return structured pricing recommendation
    #
    analysis_prompt = f"""You are a pricing analyst for handmade artisan products.

I need you to research competitive pricing for this product:

Product Type: {product_info['product_type']}
Materials: {', '.join(product_info['materials'])}
Style: {', '.join(product_info['style_keywords'])}

Search for similar handmade/artisan products to understand the market pricing.
Focus on:
- Etsy, artisan marketplaces, independent jewelry makers
- Products with similar materials and style
- Handmade/artisan items (not mass-produced)

After searching, provide a JSON response with this structure:
{{
    "suggested_price": <number>,
    "price_range": {{"low": <number>, "high": <number>}},
    "reasoning": "<explanation of pricing based on search results>",
    "sources": <number of comparable items found>
}}

Be conservative with pricing - it's better to price competitively than to overprice.
Consider that this is a single artisan piece."""

    # Step 3: Call Claude with web search tool
    # HINT: Define the web_search tool in the tools parameter
    #
    # message = anthropic_client.messages.create(
    #     model="claude-sonnet-4-20250514",
    #     max_tokens=4096,
    #     tools=[
    #         {
    #             "type": "web_search_20250305",
    #             "name": "web_search"
    #         }
    #     ],
    #     messages=[
    #         {
    #             "role": "user",
    #             "content": analysis_prompt
    #         }
    #     ]
    # )

    # Step 4: Handle tool use in response
    # Claude may use the tool multiple times. We need to:
    # 1. Check if Claude used a tool (stop_reason == "tool_use")
    # 2. If yes, extract tool results and continue the conversation
    # 3. Continue until Claude gives a final answer (stop_reason == "end_turn")
    #
    # HINT: This is the tricky part! Tool use creates a back-and-forth:
    # - Claude says "I'll search for X" (tool_use block)
    # - We tell Claude "Here are the search results" (tool_result)
    # - Claude analyzes and responds with final answer
    #
    # For this workshop, we can use a simpler approach:
    # The API automatically handles tool execution, so we just need to
    # extract the final text response that contains our JSON.

    # Step 5: Extract final response text
    # HINT: Look for text content in the response
    # After tool use completes, Claude will provide text with the JSON
    #
    # response_text = ""
    # for block in message.content:
    #     if block.type == "text":
    #         response_text += block.text

    # Step 6: Parse JSON from response
    # HINT: Claude might wrap JSON in markdown code blocks, so clean it
    # response_text = response_text.strip()
    # if response_text.startswith("```json"):
    #     response_text = response_text.split("```json")[1].split("```")[0]
    # elif response_text.startswith("```"):
    #     response_text = response_text.split("```")[1].split("```")[0]
    #
    # try:
    #     pricing_data = json.loads(response_text.strip())
    # except json.JSONDecodeError as e:
    #     raise ValueError(
    #         f"Failed to parse pricing JSON: {e}\n"
    #         f"Response was: {response_text[:200]}..."
    #     )

    # Step 7: Validate response structure
    # required_fields = ['suggested_price', 'price_range', 'reasoning', 'sources']
    # missing = [f for f in required_fields if f not in pricing_data]
    # if missing:
    #     raise ValueError(f"Missing required fields: {missing}")

    # Step 8: Validate price_range structure
    # if 'low' not in pricing_data['price_range'] or 'high' not in pricing_data['price_range']:
    #     raise ValueError("price_range must have 'low' and 'high' keys")

    # Step 9: Ensure suggested_price is within range
    # suggested = pricing_data['suggested_price']
    # low = pricing_data['price_range']['low']
    # high = pricing_data['price_range']['high']
    #
    # if not (low <= suggested <= high):
    #     print(f"⚠️  Warning: Suggested price ${suggested} outside range ${low}-${high}")

    # Step 10: Return validated pricing data
    # return pricing_data

    # REMOVE THIS LINE when you implement:
    raise NotImplementedError(
        "research_price() not yet implemented!\n"
        "Follow the TODO comments and hints above to implement pricing research.\n"
        "\n"
        "Key steps:\n"
        "1. Build search query from product_info\n"
        "2. Call Claude with web_search tool\n"
        "3. Handle tool use in response\n"
        "4. Parse JSON pricing recommendation\n"
        "5. Validate and return results\n"
        "\n"
        "Note: Tool use is more complex than simple API calls!\n"
        "Claude decides when to search, we provide results, it analyzes.\n"
    )


def validate_pricing(pricing: Dict) -> bool:
    """
    Validate that pricing dict has required fields with correct types.

    Helper function for testing your research_price() implementation.
    PROVIDED complete as a reference.

    Args:
        pricing: Dict returned from research_price()

    Returns:
        True if valid, False otherwise
    """
    required_fields = {
        'suggested_price': (int, float),
        'price_range': dict,
        'reasoning': str,
        'sources': int
    }

    for field, expected_type in required_fields.items():
        if field not in pricing:
            print(f"❌ Missing field: {field}")
            return False

        if not isinstance(pricing[field], expected_type):
            print(f"❌ Wrong type for {field}: expected {expected_type}, got {type(pricing[field])}")
            return False

    # Validate price_range structure
    if 'low' not in pricing['price_range'] or 'high' not in pricing['price_range']:
        print("❌ price_range missing 'low' or 'high'")
        return False

    # Validate price values are positive
    if pricing['suggested_price'] <= 0:
        print("❌ suggested_price must be positive")
        return False

    if pricing['price_range']['low'] <= 0 or pricing['price_range']['high'] <= 0:
        print("❌ price_range values must be positive")
        return False

    # Validate range makes sense
    if pricing['price_range']['low'] > pricing['price_range']['high']:
        print("❌ price_range: low must be <= high")
        return False

    # Warn if suggested price is outside range
    suggested = pricing['suggested_price']
    low = pricing['price_range']['low']
    high = pricing['price_range']['high']

    if not (low <= suggested <= high):
        print(f"⚠️  Warning: suggested_price ${suggested} is outside range ${low}-${high}")

    return True


# Example usage for testing
if __name__ == "__main__":
    """
    Test the price researcher.

    Usage:
        python -m src.tools.price_researcher
    """
    import sys
    import os
    from dotenv import load_dotenv

    load_dotenv()

    print("💰 Testing Price Researcher\n")

    # Check for API key
    api_key = os.getenv('ANTHROPIC_API_KEY')
    if not api_key:
        print("❌ ANTHROPIC_API_KEY not set in .env file")
        sys.exit(1)

    client = anthropic.Anthropic(api_key=api_key)

    # Test with sample product info
    sample_product = {
        "product_type": "pendant necklace",
        "materials": ["sterling silver", "turquoise stone"],
        "colors": ["silver", "turquoise blue"],
        "style_keywords": ["southwestern", "handcrafted", "boho"],
        "estimated_size": "pendant: 1.5 inches, chain: 18 inches"
    }

    try:
        print("Researching pricing for:")
        print(json.dumps(sample_product, indent=2))
        print("\nThis may take 30-60 seconds (web search is involved)...\n")

        pricing = research_price(sample_product, client)

        print("✅ Pricing research complete!\n")
        print(json.dumps(pricing, indent=2))

        print("\n" + "="*60)
        if validate_pricing(pricing):
            print("✅ Pricing validation passed!")
        else:
            print("❌ Pricing validation failed")
            sys.exit(1)

    except NotImplementedError as e:
        print(f"📝 {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
