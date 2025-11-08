"""
Tests for Image Analyzer

These tests validate that your image analysis implementation:
- Returns properly structured data
- Handles various product types correctly
- Extracts meaningful information from images

Run with: pytest tests/test_image_analyzer.py -v
Run with timeout: pytest tests/test_image_analyzer.py -v --timeout=60
"""

import pytest
import os
from pathlib import Path
from src.tools.image_analyzer import analyze_image, validate_product_info
import anthropic


@pytest.fixture
def anthropic_client():
    """Fixture for Anthropic client"""
    api_key = os.getenv('ANTHROPIC_API_KEY')
    if not api_key:
        pytest.skip("ANTHROPIC_API_KEY not set - cannot test image analysis")
    return anthropic.Anthropic(api_key=api_key)


@pytest.fixture
def sample_images():
    """Paths to sample product images"""
    return {
        'pendant': 'data/sample_products/silver_pendant.jpg',
        'earrings': 'data/sample_products/ceramic_earrings.jpg',
        'bracelet': 'data/sample_products/brass_bracelet.jpg'
    }


def test_analyze_silver_pendant(anthropic_client, sample_images):
    """Test analysis of silver pendant sample"""
    if not Path(sample_images['pendant']).exists():
        pytest.skip("Sample pendant image not found")

    result = analyze_image(sample_images['pendant'], anthropic_client)

    # Check all required fields are present
    assert 'product_type' in result, "Missing product_type"
    assert 'materials' in result, "Missing materials"
    assert 'colors' in result, "Missing colors"
    assert 'style_keywords' in result, "Missing style_keywords"
    assert 'estimated_size' in result, "Missing estimated_size"

    # Check field types
    assert isinstance(result['product_type'], str), "product_type should be string"
    assert isinstance(result['materials'], list), "materials should be list"
    assert isinstance(result['colors'], list), "colors should be list"
    assert isinstance(result['style_keywords'], list), "style_keywords should be list"
    assert isinstance(result['estimated_size'], str), "estimated_size should be string"

    # Check lists aren't empty
    assert len(result['materials']) > 0, "materials list is empty"
    assert len(result['colors']) > 0, "colors list is empty"
    assert len(result['style_keywords']) > 0, "style_keywords list is empty"

    # Check product_type is descriptive (not too short)
    assert len(result['product_type']) > 3, "product_type too short"

    # For pendant, should identify it as necklace/pendant
    product_type_lower = result['product_type'].lower()
    assert 'necklace' in product_type_lower or 'pendant' in product_type_lower, \
        f"Expected pendant/necklace in product_type, got: {result['product_type']}"

    print(f"\n✅ Silver pendant analysis:")
    print(f"   Type: {result['product_type']}")
    print(f"   Materials: {', '.join(result['materials'])}")
    print(f"   Style: {', '.join(result['style_keywords'][:3])}")


def test_analyze_ceramic_earrings(anthropic_client, sample_images):
    """Test analysis of ceramic earrings sample"""
    if not Path(sample_images['earrings']).exists():
        pytest.skip("Sample earrings image not found")

    result = analyze_image(sample_images['earrings'], anthropic_client)

    # Validate structure
    assert validate_product_info(result), "Product info validation failed"

    # Check product type mentions earrings
    assert 'earring' in result['product_type'].lower(), \
        f"Expected 'earring' in product_type, got: {result['product_type']}"

    print(f"\n✅ Ceramic earrings analysis:")
    print(f"   Type: {result['product_type']}")
    print(f"   Materials: {', '.join(result['materials'])}")


def test_analyze_brass_bracelet(anthropic_client, sample_images):
    """Test analysis of brass bracelet sample"""
    if not Path(sample_images['bracelet']).exists():
        pytest.skip("Sample bracelet image not found")

    result = analyze_image(sample_images['bracelet'], anthropic_client)

    # Validate structure
    assert validate_product_info(result), "Product info validation failed"

    # Check product type mentions bracelet or cuff
    product_type_lower = result['product_type'].lower()
    assert 'bracelet' in product_type_lower or 'cuff' in product_type_lower, \
        f"Expected bracelet/cuff in product_type, got: {result['product_type']}"

    print(f"\n✅ Brass bracelet analysis:")
    print(f"   Type: {result['product_type']}")
    print(f"   Materials: {', '.join(result['materials'])}")


def test_validate_product_info_structure():
    """Test that validate_product_info correctly validates structure"""
    # Valid product info
    valid_info = {
        'product_type': 'test necklace',
        'materials': ['silver', 'stone'],
        'colors': ['blue', 'silver'],
        'style_keywords': ['modern', 'minimal'],
        'estimated_size': '18 inches'
    }
    assert validate_product_info(valid_info), "Should validate correct structure"

    # Missing field
    invalid_missing = valid_info.copy()
    del invalid_missing['product_type']
    assert not validate_product_info(invalid_missing), "Should reject missing field"

    # Wrong type
    invalid_type = valid_info.copy()
    invalid_type['materials'] = 'silver'  # Should be list, not string
    assert not validate_product_info(invalid_type), "Should reject wrong type"


def test_file_not_found(anthropic_client):
    """Test that analyze_image raises FileNotFoundError for missing images"""
    with pytest.raises(FileNotFoundError):
        analyze_image('nonexistent_image.jpg', anthropic_client)


def test_returns_consistent_structure(anthropic_client, sample_images):
    """Test that multiple calls return consistent structure"""
    if not Path(sample_images['pendant']).exists():
        pytest.skip("Sample pendant image not found")

    result1 = analyze_image(sample_images['pendant'], anthropic_client)
    result2 = analyze_image(sample_images['pendant'], anthropic_client)

    # Both should have same structure (even if content varies slightly)
    assert set(result1.keys()) == set(result2.keys()), \
        "Inconsistent keys between calls"

    for key in result1.keys():
        assert type(result1[key]) == type(result2[key]), \
            f"Inconsistent type for {key}"


@pytest.mark.slow
def test_all_sample_images(anthropic_client, sample_images):
    """Comprehensive test across all sample images"""
    results = {}

    for name, path in sample_images.items():
        if not Path(path).exists():
            print(f"⚠️  Skipping {name}: file not found")
            continue

        print(f"\n📸 Analyzing {name}...")
        result = analyze_image(path, anthropic_client)

        assert validate_product_info(result), f"Validation failed for {name}"
        results[name] = result

        print(f"   ✅ {result['product_type']}")

    assert len(results) > 0, "No sample images were analyzed"
    print(f"\n✅ Successfully analyzed {len(results)} sample images")


if __name__ == '__main__':
    """Run tests directly"""
    pytest.main([__file__, '-v'])
