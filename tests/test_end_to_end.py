"""
End-to-end test of full Luna pipeline

This test validates the complete flow from product photo to Shopify listing.
It's the ultimate validation that Luna works!

Run with: pytest tests/test_end_to_end.py -v
Note: This test makes real API calls and may take 1-2 minutes
"""

import pytest
import os
from pathlib import Path
from src.agent.luna import ListingAgentLuna
from src.tools.shopify_creator import ShopifyCreator
import anthropic


@pytest.fixture
def anthropic_client():
    """Fixture for Anthropic client"""
    api_key = os.getenv('ANTHROPIC_API_KEY')
    if not api_key:
        pytest.skip("ANTHROPIC_API_KEY not set")
    return anthropic.Anthropic(api_key=api_key)


@pytest.fixture
def shopify_client():
    """Fixture for ShopifyCreator"""
    if not os.getenv('SHOPIFY_STORE_URL') or not os.getenv('SHOPIFY_ACCESS_TOKEN'):
        pytest.skip("Shopify credentials not set")
    try:
        return ShopifyCreator()
    except ValueError as e:
        pytest.skip(f"Shopify setup failed: {e}")


@pytest.fixture
def luna(anthropic_client, shopify_client):
    """Fixture for fully configured Luna"""
    return ListingAgentLuna(anthropic_client, shopify_client)


@pytest.fixture
def sample_images():
    """Paths to sample product images"""
    return {
        'pendant': 'data/sample_products/silver_pendant.jpg',
        'earrings': 'data/sample_products/ceramic_earrings.jpg',
        'bracelet': 'data/sample_products/brass_bracelet.jpg'
    }


@pytest.mark.integration
@pytest.mark.slow
def test_full_listing_creation_pendant(luna, sample_images, shopify_client):
    """Test complete flow from photo to draft listing for pendant"""
    image_path = sample_images['pendant']

    if not Path(image_path).exists():
        pytest.skip("Sample pendant image not found")

    print(f"\n🤖 Running full Luna pipeline for pendant...")

    # Run Luna
    result = luna.create_listing_from_photo(image_path)

    # Validate result structure
    assert 'draft_id' in result, "Result should contain draft_id"
    assert 'preview_url' in result, "Result should contain preview_url"
    assert 'title' in result, "Result should contain title"
    assert 'price' in result, "Result should contain price"
    assert 'needs_approval' in result, "Result should indicate needs_approval"
    assert 'product_info' in result, "Result should contain product_info"
    assert 'pricing' in result, "Result should contain pricing"

    # Verify it requires approval
    assert result['needs_approval'] == True, "Should always require human approval"

    # Validate title
    assert isinstance(result['title'], str), "Title should be string"
    assert len(result['title']) > 0, "Title should not be empty"
    assert len(result['title']) <= 70, "Title should be <= 70 chars for SEO"

    # Validate price
    assert isinstance(result['price'], (int, float)), "Price should be numeric"
    assert result['price'] > 0, "Price should be positive"

    # Validate product_info structure
    assert 'product_type' in result['product_info']
    assert 'materials' in result['product_info']
    assert 'style_keywords' in result['product_info']

    # Validate pricing structure
    assert 'suggested_price' in result['pricing']
    assert 'price_range' in result['pricing']

    # Price should include markup
    base_price = result['pricing']['suggested_price']
    final_price = result['price']
    assert final_price >= base_price, "Final price should include markup"

    print(f"\n✅ Full pipeline succeeded!")
    print(f"   Title: {result['title']}")
    print(f"   Price: ${result['price']:.2f}")
    print(f"   Draft ID: {result['draft_id']}")
    print(f"   Preview: {result['preview_url']}")

    # Clean up - delete the test listing
    try:
        shopify_client.delete_product(result['draft_id'])
        print(f"   🗑️  Cleaned up test listing")
    except:
        print(f"   ⚠️  Could not delete test listing - please delete manually")


@pytest.mark.integration
@pytest.mark.slow
def test_full_listing_creation_earrings(luna, sample_images, shopify_client):
    """Test complete flow for ceramic earrings"""
    image_path = sample_images['earrings']

    if not Path(image_path).exists():
        pytest.skip("Sample earrings image not found")

    print(f"\n🤖 Running full Luna pipeline for earrings...")

    result = luna.create_listing_from_photo(image_path)

    # Basic validation
    assert 'draft_id' in result
    assert 'title' in result
    assert 'price' in result

    # Product type should mention earrings
    product_type = result['product_info']['product_type'].lower()
    assert 'earring' in product_type, \
        f"Expected earrings in product type, got: {result['product_info']['product_type']}"

    print(f"   ✅ Earrings: {result['title']} - ${result['price']:.2f}")

    # Clean up
    try:
        shopify_client.delete_product(result['draft_id'])
    except:
        pass


@pytest.mark.integration
@pytest.mark.slow
def test_full_listing_creation_bracelet(luna, sample_images, shopify_client):
    """Test complete flow for brass bracelet"""
    image_path = sample_images['bracelet']

    if not Path(image_path).exists():
        pytest.skip("Sample bracelet image not found")

    print(f"\n🤖 Running full Luna pipeline for bracelet...")

    result = luna.create_listing_from_photo(image_path)

    assert 'draft_id' in result
    assert 'title' in result

    # Product type should mention bracelet
    product_type = result['product_info']['product_type'].lower()
    assert 'bracelet' in product_type or 'cuff' in product_type, \
        f"Expected bracelet/cuff in product type, got: {result['product_info']['product_type']}"

    print(f"   ✅ Bracelet: {result['title']} - ${result['price']:.2f}")

    # Clean up
    try:
        shopify_client.delete_product(result['draft_id'])
    except:
        pass


def test_luna_initialization(anthropic_client, shopify_client):
    """Test that Luna initializes correctly"""
    luna = ListingAgentLuna(anthropic_client, shopify_client)

    assert luna.anthropic is not None
    assert luna.shopify is not None
    assert hasattr(luna, 'auto_publish')
    assert hasattr(luna, 'price_markup')
    assert hasattr(luna, 'max_description_length')


def test_luna_file_not_found(luna):
    """Test that Luna handles missing images gracefully"""
    with pytest.raises(FileNotFoundError):
        luna.create_listing_from_photo('nonexistent_image.jpg')


@pytest.mark.integration
@pytest.mark.slow
def test_batch_processing(luna, sample_images, shopify_client):
    """Test batch processing of multiple images"""
    # Create a temp directory with sample images
    import tempfile
    import shutil

    with tempfile.TemporaryDirectory() as temp_dir:
        # Copy sample images to temp directory
        copied = 0
        for name, path in sample_images.items():
            if Path(path).exists():
                dest = Path(temp_dir) / Path(path).name
                shutil.copy(path, dest)
                copied += 1

        if copied == 0:
            pytest.skip("No sample images available for batch test")

        print(f"\n🤖 Running batch processing on {copied} images...")

        results = luna.batch_create_listings(temp_dir)

        assert len(results) == copied, "Should process all images"

        # Count successes
        successes = sum(1 for r in results if r.get('success'))
        print(f"   ✅ {successes}/{copied} listings created")

        # Clean up created listings
        for result in results:
            if result.get('success'):
                try:
                    draft_id = result['result']['draft_id']
                    shopify_client.delete_product(draft_id)
                except:
                    pass


@pytest.mark.integration
def test_review_and_publish_workflow(luna, sample_images, shopify_client):
    """Test the human-in-the-loop review workflow"""
    image_path = sample_images['pendant']

    if not Path(image_path).exists():
        pytest.skip("Sample pendant image not found")

    # Create a draft
    result = luna.create_listing_from_photo(image_path)
    draft_id = result['draft_id']

    # Test that auto_approve works
    published = luna.review_and_publish(draft_id, auto_approve=True)

    # In workshop mode, it should NOT publish even with auto_approve
    if luna.workshop_mode:
        assert published == False, "Workshop mode should prevent auto-publish"
    else:
        assert published == True, "Should publish when auto_approve=True"

    # Clean up
    try:
        shopify_client.delete_product(draft_id)
    except:
        pass


@pytest.mark.integration
@pytest.mark.slow
def test_price_markup_applied(luna, sample_images, shopify_client):
    """Test that price markup is correctly applied"""
    image_path = sample_images['pendant']

    if not Path(image_path).exists():
        pytest.skip("Sample pendant image not found")

    result = luna.create_listing_from_photo(image_path)

    base_price = result['pricing']['suggested_price']
    final_price = result['price']
    markup = luna.price_markup

    expected_price = base_price * (1 + markup)

    # Allow for small floating point differences
    assert abs(final_price - expected_price) < 0.01, \
        f"Price markup not applied correctly: expected ${expected_price:.2f}, got ${final_price:.2f}"

    print(f"   ✅ Markup verified: ${base_price:.2f} + {markup*100}% = ${final_price:.2f}")

    # Clean up
    try:
        shopify_client.delete_product(result['draft_id'])
    except:
        pass


if __name__ == '__main__':
    """Run tests directly"""
    pytest.main([__file__, '-v', '-s'])
