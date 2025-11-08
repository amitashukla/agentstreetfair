"""
Tests for Shopify Creator

These tests validate the Shopify API integration.
Note: These require valid Shopify credentials and will create real draft listings.

Run with: pytest tests/test_shopify_creator.py -v
"""

import pytest
import os
from pathlib import Path
from src.tools.shopify_creator import ShopifyCreator


@pytest.fixture
def shopify_client():
    """Fixture for ShopifyCreator"""
    # Check for required env vars
    if not os.getenv('SHOPIFY_STORE_URL') or not os.getenv('SHOPIFY_ACCESS_TOKEN'):
        pytest.skip("Shopify credentials not set - cannot test Shopify integration")

    try:
        return ShopifyCreator()
    except ValueError as e:
        pytest.skip(f"Shopify setup failed: {e}")


@pytest.fixture
def sample_product_data():
    """Sample data for creating test listings"""
    return {
        'title': 'Test Product - Automated Test - Please Delete',
        'description': '<p>This is a test product created by automated tests. It should be deleted.</p>',
        'price': 1.00,
        'vendor': 'Test Vendor',
        'product_type': 'Test'
    }


@pytest.fixture
def sample_image():
    """Path to sample image for testing"""
    image_path = 'data/sample_products/silver_pendant.jpg'
    if not Path(image_path).exists():
        pytest.skip("Sample image not found for testing")
    return image_path


def test_shopify_creator_initialization():
    """Test that ShopifyCreator initializes with env vars"""
    if not os.getenv('SHOPIFY_STORE_URL') or not os.getenv('SHOPIFY_ACCESS_TOKEN'):
        pytest.skip("Shopify credentials not set")

    client = ShopifyCreator()

    assert client.store_url is not None
    assert client.access_token is not None
    assert client.api_version is not None
    assert client.base_url is not None
    assert 'X-Shopify-Access-Token' in client.headers


def test_shopify_creator_missing_credentials():
    """Test that ShopifyCreator raises error without credentials"""
    # Temporarily clear env vars
    old_url = os.getenv('SHOPIFY_STORE_URL')
    old_token = os.getenv('SHOPIFY_ACCESS_TOKEN')

    os.environ.pop('SHOPIFY_STORE_URL', None)
    os.environ.pop('SHOPIFY_ACCESS_TOKEN', None)

    with pytest.raises(ValueError, match="Missing Shopify credentials"):
        ShopifyCreator()

    # Restore env vars
    if old_url:
        os.environ['SHOPIFY_STORE_URL'] = old_url
    if old_token:
        os.environ['SHOPIFY_ACCESS_TOKEN'] = old_token


@pytest.mark.integration
def test_create_draft_listing(shopify_client, sample_product_data, sample_image):
    """Test creating a draft product listing"""
    result = shopify_client.create_draft_listing(
        title=sample_product_data['title'],
        description=sample_product_data['description'],
        price=sample_product_data['price'],
        image_path=sample_image,
        vendor=sample_product_data['vendor'],
        product_type=sample_product_data['product_type']
    )

    # Verify result structure
    assert 'id' in result, "Result should contain product ID"
    assert 'preview_url' in result, "Result should contain preview URL"
    assert 'title' in result, "Result should contain title"
    assert 'status' in result, "Result should contain status"
    assert 'price' in result, "Result should contain price"

    # Verify it's a draft
    assert result['status'] == 'draft', "Product should be created as draft"

    # Verify title matches
    assert result['title'] == sample_product_data['title']

    # Verify price matches (approximately, accounting for float precision)
    assert abs(result['price'] - sample_product_data['price']) < 0.01

    print(f"\n✅ Created draft listing:")
    print(f"   ID: {result['id']}")
    print(f"   Preview: {result['preview_url']}")
    print(f"   Status: {result['status']}")

    # Clean up - delete the test product
    try:
        shopify_client.delete_product(result['id'])
        print(f"   🗑️  Cleaned up test product")
    except:
        print(f"   ⚠️  Could not delete test product - please delete manually")


@pytest.mark.integration
def test_create_listing_without_image(shopify_client, sample_product_data):
    """Test creating listing with invalid image path (should still work)"""
    # Create a temporary test with non-existent image
    # The implementation should handle this gracefully
    temp_image = 'nonexistent_test_image.jpg'

    # This should raise an error since we validate image exists
    with pytest.raises(FileNotFoundError):
        shopify_client.create_draft_listing(
            title=sample_product_data['title'],
            description=sample_product_data['description'],
            price=sample_product_data['price'],
            image_path=temp_image
        )


@pytest.mark.integration
def test_list_products(shopify_client):
    """Test listing products from store"""
    products = shopify_client.list_products(limit=5)

    assert isinstance(products, list), "Should return a list"
    # Store might be empty, so we can't assert len > 0
    print(f"\n✅ Found {len(products)} products in store")

    if len(products) > 0:
        # Check structure of first product
        first = products[0]
        assert 'id' in first
        assert 'title' in first
        assert 'variants' in first


@pytest.mark.integration
def test_get_product(shopify_client):
    """Test retrieving a specific product"""
    # First, list products to get a valid ID
    products = shopify_client.list_products(limit=1)

    if len(products) == 0:
        pytest.skip("No products in store to test get_product")

    product_id = products[0]['id']
    product = shopify_client.get_product(product_id)

    assert product is not None
    assert product['id'] == product_id
    print(f"\n✅ Retrieved product: {product['title']}")


@pytest.mark.integration
def test_invalid_product_id(shopify_client):
    """Test that getting non-existent product raises error"""
    invalid_id = '99999999999999'

    with pytest.raises(Exception, match="not found"):
        shopify_client.get_product(invalid_id)


def test_create_listing_validates_title(shopify_client, sample_product_data, sample_image):
    """Test that create_draft_listing validates title length"""
    # Title too long
    with pytest.raises(ValueError, match="Title must be"):
        shopify_client.create_draft_listing(
            title='x' * 300,  # Exceeds 255 char limit
            description=sample_product_data['description'],
            price=sample_product_data['price'],
            image_path=sample_image
        )

    # Empty title
    with pytest.raises(ValueError, match="Title must be"):
        shopify_client.create_draft_listing(
            title='',
            description=sample_product_data['description'],
            price=sample_product_data['price'],
            image_path=sample_image
        )


def test_create_listing_validates_price(shopify_client, sample_product_data, sample_image):
    """Test that create_draft_listing validates price"""
    # Negative price
    with pytest.raises(ValueError, match="Price must be positive"):
        shopify_client.create_draft_listing(
            title=sample_product_data['title'],
            description=sample_product_data['description'],
            price=-10.00,
            image_path=sample_image
        )

    # Zero price
    with pytest.raises(ValueError, match="Price must be positive"):
        shopify_client.create_draft_listing(
            title=sample_product_data['title'],
            description=sample_product_data['description'],
            price=0.00,
            image_path=sample_image
        )


if __name__ == '__main__':
    """Run tests directly"""
    pytest.main([__file__, '-v'])
