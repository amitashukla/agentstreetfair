"""
Tests for Price Researcher

These tests validate that your pricing research implementation:
- Returns properly structured pricing data
- Uses web search appropriately
- Provides reasonable price recommendations

Run with: pytest tests/test_price_researcher.py -v
Note: These tests make real API calls and may take 30-60 seconds each
"""

import pytest
import os
from src.tools.price_researcher import research_price, validate_pricing
import anthropic


@pytest.fixture
def anthropic_client():
    """Fixture for Anthropic client"""
    api_key = os.getenv('ANTHROPIC_API_KEY')
    if not api_key:
        pytest.skip("ANTHROPIC_API_KEY not set - cannot test price research")
    return anthropic.Anthropic(api_key=api_key)


@pytest.fixture
def sample_products():
    """Sample product info for testing"""
    return {
        'pendant': {
            'product_type': 'pendant necklace',
            'materials': ['sterling silver', 'turquoise stone'],
            'colors': ['silver', 'turquoise blue'],
            'style_keywords': ['southwestern', 'handcrafted', 'boho'],
            'estimated_size': 'pendant: 1.5 inches, chain: 18 inches'
        },
        'earrings': {
            'product_type': 'drop earrings',
            'materials': ['ceramic', 'glaze'],
            'colors': ['white', 'blue'],
            'style_keywords': ['minimalist', 'geometric', 'modern'],
            'estimated_size': 'drop length: 2 inches'
        },
        'bracelet': {
            'product_type': 'cuff bracelet',
            'materials': ['brass', 'hammered metal'],
            'colors': ['gold', 'brass'],
            'style_keywords': ['industrial', 'modern', 'adjustable'],
            'estimated_size': 'adjustable, fits most wrists'
        }
    }


@pytest.mark.slow
def test_research_pendant_pricing(anthropic_client, sample_products):
    """Test pricing research for silver pendant"""
    product_info = sample_products['pendant']

    print(f"\n💰 Researching pricing for: {product_info['product_type']}")
    result = research_price(product_info, anthropic_client)

    # Check all required fields
    assert 'suggested_price' in result, "Missing suggested_price"
    assert 'price_range' in result, "Missing price_range"
    assert 'reasoning' in result, "Missing reasoning"
    assert 'sources' in result, "Missing sources"

    # Check types
    assert isinstance(result['suggested_price'], (int, float)), \
        "suggested_price should be numeric"
    assert isinstance(result['price_range'], dict), \
        "price_range should be dict"
    assert isinstance(result['reasoning'], str), \
        "reasoning should be string"
    assert isinstance(result['sources'], int), \
        "sources should be int"

    # Check price_range structure
    assert 'low' in result['price_range'], "price_range missing 'low'"
    assert 'high' in result['price_range'], "price_range missing 'high'"

    # Validate pricing makes sense
    assert result['suggested_price'] > 0, "Price should be positive"
    assert result['price_range']['low'] > 0, "Low price should be positive"
    assert result['price_range']['high'] > 0, "High price should be positive"
    assert result['price_range']['low'] <= result['price_range']['high'], \
        "Low price should be <= high price"

    # Reasoning should be substantive
    assert len(result['reasoning']) > 20, \
        "Reasoning should provide substantial explanation"

    # Should have found at least one source
    assert result['sources'] >= 1, "Should find at least 1 comparable product"

    print(f"   ✅ Suggested price: ${result['suggested_price']:.2f}")
    print(f"   📊 Range: ${result['price_range']['low']:.2f} - ${result['price_range']['high']:.2f}")
    print(f"   📝 Reasoning: {result['reasoning'][:100]}...")
    print(f"   🔍 Sources: {result['sources']}")


@pytest.mark.slow
def test_research_earrings_pricing(anthropic_client, sample_products):
    """Test pricing research for ceramic earrings"""
    product_info = sample_products['earrings']

    result = research_price(product_info, anthropic_client)

    # Validate using helper function
    assert validate_pricing(result), "Pricing validation failed"

    # Ceramic earrings should generally be less expensive than silver
    # (but this is not a hard rule, just a sanity check)
    assert result['suggested_price'] < 200, \
        "Ceramic earrings price seems too high (sanity check)"

    print(f"\n   ✅ Ceramic earrings: ${result['suggested_price']:.2f}")


@pytest.mark.slow
def test_research_bracelet_pricing(anthropic_client, sample_products):
    """Test pricing research for brass bracelet"""
    product_info = sample_products['bracelet']

    result = research_price(product_info, anthropic_client)

    assert validate_pricing(result), "Pricing validation failed"

    print(f"\n   ✅ Brass bracelet: ${result['suggested_price']:.2f}")


def test_validate_pricing_function():
    """Test that validate_pricing correctly validates structure"""
    # Valid pricing
    valid_pricing = {
        'suggested_price': 45.00,
        'price_range': {'low': 35.00, 'high': 65.00},
        'reasoning': 'Based on market research...',
        'sources': 5
    }
    assert validate_pricing(valid_pricing), "Should validate correct structure"

    # Missing field
    invalid_missing = valid_pricing.copy()
    del invalid_missing['suggested_price']
    assert not validate_pricing(invalid_missing), "Should reject missing field"

    # Wrong type
    invalid_type = valid_pricing.copy()
    invalid_type['sources'] = '5'  # Should be int, not string
    assert not validate_pricing(invalid_type), "Should reject wrong type"

    # Invalid price (negative)
    invalid_price = valid_pricing.copy()
    invalid_price['suggested_price'] = -10
    assert not validate_pricing(invalid_price), "Should reject negative price"

    # Invalid range (low > high)
    invalid_range = valid_pricing.copy()
    invalid_range['price_range'] = {'low': 100, 'high': 50}
    assert not validate_pricing(invalid_range), "Should reject invalid range"


def test_pricing_reasonableness(anthropic_client, sample_products):
    """Test that prices are in a reasonable range for handmade jewelry"""
    product_info = sample_products['pendant']

    result = research_price(product_info, anthropic_client)

    # Basic sanity checks for handmade jewelry pricing
    assert 5 <= result['suggested_price'] <= 1000, \
        "Price outside reasonable range for handmade jewelry"

    assert result['price_range']['high'] <= 2000, \
        "High end of range seems unreasonable for artisan jewelry"

    # Range shouldn't be too narrow or too wide
    range_span = result['price_range']['high'] - result['price_range']['low']
    assert range_span > 0, "Range should have some span"
    assert range_span < result['suggested_price'] * 3, \
        "Range seems too wide (sanity check)"


@pytest.mark.slow
def test_consistent_structure_multiple_calls(anthropic_client, sample_products):
    """Test that multiple calls return consistent structure"""
    product_info = sample_products['pendant']

    result1 = research_price(product_info, anthropic_client)
    result2 = research_price(product_info, anthropic_client)

    # Both should have same structure
    assert set(result1.keys()) == set(result2.keys()), \
        "Inconsistent keys between calls"

    for key in result1.keys():
        assert type(result1[key]) == type(result2[key]), \
            f"Inconsistent type for {key}"

    # Prices might vary slightly between calls, but should be in similar range
    # (within 50% of each other)
    price_ratio = max(result1['suggested_price'], result2['suggested_price']) / \
                  min(result1['suggested_price'], result2['suggested_price'])
    assert price_ratio < 2.0, \
        f"Prices vary too much between calls: ${result1['suggested_price']} vs ${result2['suggested_price']}"


if __name__ == '__main__':
    """Run tests directly"""
    pytest.main([__file__, '-v'])
