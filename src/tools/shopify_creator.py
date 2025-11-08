"""
Shopify Creator - API Wrapper for Product Listing

This module is PROVIDED complete as a reference for API integration patterns.
You don't need to modify this, but studying it will help you understand
how to structure API clients in production code.

Key patterns demonstrated:
- Environment variable configuration
- Error handling for external APIs
- Human-in-the-loop pattern (draft before publish)
- Clean method interfaces
"""

import os
import requests
import base64
from typing import Dict, Optional, List
from pathlib import Path


class ShopifyCreator:
    """
    Wrapper for Shopify REST API focused on product creation.

    Handles authentication, request formatting, and error handling.
    Implements human-in-the-loop pattern by creating drafts that require approval.

    Usage:
        shopify = ShopifyCreator()
        result = shopify.create_draft_listing(
            title="Silver Pendant Necklace",
            description="Beautiful handcrafted pendant...",
            price=45.00,
            image_path="path/to/image.jpg"
        )
        print(f"Draft created: {result['preview_url']}")
    """

    def __init__(self):
        """
        Initialize Shopify client with credentials from environment.

        Raises:
            ValueError: If required credentials are missing
        """
        self.store_url = os.getenv('SHOPIFY_STORE_URL')
        self.access_token = os.getenv('SHOPIFY_ACCESS_TOKEN')
        self.api_version = os.getenv('SHOPIFY_API_VERSION', '2024-01')

        if not self.store_url or not self.access_token:
            raise ValueError(
                "Missing Shopify credentials. "
                "Set SHOPIFY_STORE_URL and SHOPIFY_ACCESS_TOKEN in your .env file. "
                "See docs/api_setup_instructions.md for help."
            )

        self.base_url = f"https://{self.store_url}/admin/api/{self.api_version}"
        self.headers = {
            "X-Shopify-Access-Token": self.access_token,
            "Content-Type": "application/json"
        }

    def create_draft_listing(
        self,
        title: str,
        description: str,
        price: float,
        image_path: str,
        vendor: str = "Artisan Finds",
        product_type: Optional[str] = None,
        tags: Optional[List[str]] = None
    ) -> Dict:
        """
        Create a draft product listing in Shopify.

        The listing is created as a draft (status='draft') to allow human review
        before publishing. This follows the human-in-the-loop pattern from Project Vend.

        Why drafts?
        - Prevents accidental publishing of incorrect data
        - Allows manual quality checks
        - Gives humans final say on pricing and descriptions

        Args:
            title: Product title (max 255 chars, SEO-optimized recommended)
            description: Product description (HTML allowed)
            price: Product price in USD (should include markup)
            image_path: Path to product image file
            vendor: Vendor name (default: "Artisan Finds")
            product_type: Product category (default: "Jewelry")
            tags: Optional list of tags for organization

        Returns:
            Dict with keys:
                - id: Shopify product ID
                - preview_url: Admin URL to review draft
                - title: Product title
                - status: Should be "draft"
                - price: Listed price

        Raises:
            FileNotFoundError: If image_path doesn't exist
            ValueError: If price is invalid
            Exception: If Shopify API returns an error

        Example:
            >>> shopify = ShopifyCreator()
            >>> result = shopify.create_draft_listing(
            ...     title="Turquoise Pendant - Boho Style - Sterling Silver",
            ...     description="<p>Handcrafted sterling silver pendant...</p>",
            ...     price=45.00,
            ...     image_path="data/sample_products/silver_pendant.jpg",
            ...     tags=["jewelry", "necklace", "boho"]
            ... )
            >>> print(result['preview_url'])
        """

        # Validate inputs
        if not title or len(title) > 255:
            raise ValueError("Title must be 1-255 characters")

        if price <= 0:
            raise ValueError(f"Price must be positive, got {price}")

        if not Path(image_path).exists():
            raise FileNotFoundError(f"Image not found: {image_path}")

        # Upload image first
        image_data = self._upload_image(image_path)

        # Build product payload
        product_data = {
            "product": {
                "title": title,
                "body_html": description,
                "vendor": vendor,
                "product_type": product_type or "Jewelry",
                "status": "draft",  # Create as draft for human review
                "tags": ", ".join(tags) if tags else "",
                "variants": [
                    {
                        "price": f"{price:.2f}",
                        "inventory_management": "shopify",
                        "inventory_quantity": 1,  # Assume single artisan item
                        "requires_shipping": True
                    }
                ]
            }
        }

        # Add image if upload succeeded
        if image_data:
            product_data["product"]["images"] = [image_data]

        # Make API request
        try:
            response = requests.post(
                f"{self.base_url}/products.json",
                json=product_data,
                headers=self.headers,
                timeout=30
            )

            # Handle response
            if response.status_code == 201:
                product = response.json()['product']
                return {
                    "id": product['id'],
                    "preview_url": f"https://{self.store_url}/admin/products/{product['id']}",
                    "title": product['title'],
                    "status": product['status'],
                    "price": float(product['variants'][0]['price'])
                }
            else:
                # Parse error message
                error_detail = response.text
                try:
                    error_json = response.json()
                    if 'errors' in error_json:
                        error_detail = str(error_json['errors'])
                except:
                    pass

                raise Exception(
                    f"Shopify API error [{response.status_code}]: {error_detail}\n"
                    f"Check that your access token has 'write_products' permission."
                )

        except requests.exceptions.Timeout:
            raise Exception(
                "Shopify API request timed out. Check your internet connection."
            )
        except requests.exceptions.RequestException as e:
            raise Exception(f"Network error communicating with Shopify: {str(e)}")

    def _upload_image(self, image_path: str) -> Optional[Dict]:
        """
        Prepare image data for product creation.

        Shopify accepts images as base64-encoded attachments.

        Args:
            image_path: Path to image file

        Returns:
            Dict with 'attachment' and 'filename' keys, or None if upload fails
        """
        try:
            with open(image_path, 'rb') as f:
                image_bytes = f.read()
                image_base64 = base64.b64encode(image_bytes).decode('utf-8')

            return {
                "attachment": image_base64,
                "filename": Path(image_path).name
            }

        except Exception as e:
            # Log warning but don't fail the whole operation
            print(f"⚠️  Warning: Could not upload image: {e}")
            print(f"   Listing will be created without image. You can add it manually.")
            return None

    def publish_draft(self, product_id: str) -> bool:
        """
        Publish a draft product listing.

        Changes status from 'draft' to 'active', making it visible in the store.
        This is the "human approval" step in the human-in-the-loop pattern.

        Args:
            product_id: Shopify product ID

        Returns:
            True if successfully published, False otherwise

        Example:
            >>> if user_approves:
            ...     shopify.publish_draft(draft_id)
        """
        try:
            response = requests.put(
                f"{self.base_url}/products/{product_id}.json",
                json={"product": {"status": "active"}},
                headers=self.headers,
                timeout=15
            )

            if response.status_code == 200:
                print(f"✅ Published product {product_id}")
                return True
            else:
                print(f"❌ Failed to publish: {response.status_code} - {response.text}")
                return False

        except Exception as e:
            print(f"❌ Error publishing product: {e}")
            return False

    def get_product(self, product_id: str) -> Dict:
        """
        Retrieve product details from Shopify.

        Useful for verifying created products or checking status.

        Args:
            product_id: Shopify product ID

        Returns:
            Dict with full product details from Shopify

        Raises:
            Exception: If product not found or API error
        """
        try:
            response = requests.get(
                f"{self.base_url}/products/{product_id}.json",
                headers=self.headers,
                timeout=15
            )

            if response.status_code == 200:
                return response.json()['product']
            elif response.status_code == 404:
                raise Exception(f"Product {product_id} not found")
            else:
                raise Exception(f"API error: {response.status_code} - {response.text}")

        except requests.exceptions.RequestException as e:
            raise Exception(f"Network error: {e}")

    def delete_product(self, product_id: str) -> bool:
        """
        Delete a product from Shopify.

        Use with caution! This is permanent.
        Mainly useful for cleaning up test products during development.

        Args:
            product_id: Shopify product ID

        Returns:
            True if successfully deleted
        """
        try:
            response = requests.delete(
                f"{self.base_url}/products/{product_id}.json",
                headers=self.headers,
                timeout=15
            )

            return response.status_code == 200

        except Exception as e:
            print(f"❌ Error deleting product: {e}")
            return False

    def list_products(self, limit: int = 50, status: str = "any") -> List[Dict]:
        """
        List products in the Shopify store.

        Args:
            limit: Maximum number of products to return (max 250)
            status: Filter by status - "active", "draft", "archived", or "any"

        Returns:
            List of product dictionaries
        """
        try:
            params = {
                "limit": min(limit, 250),
                "status": status
            }

            response = requests.get(
                f"{self.base_url}/products.json",
                headers=self.headers,
                params=params,
                timeout=15
            )

            if response.status_code == 200:
                return response.json().get('products', [])
            else:
                print(f"❌ Error listing products: {response.status_code}")
                return []

        except Exception as e:
            print(f"❌ Error listing products: {e}")
            return []


# Example usage (for reference)
if __name__ == "__main__":
    """
    Example usage of ShopifyCreator.

    To run this example:
    1. Set up your .env file with Shopify credentials
    2. Run: python -m src.tools.shopify_creator
    """
    from dotenv import load_dotenv
    load_dotenv()

    try:
        shopify = ShopifyCreator()
        print("✅ ShopifyCreator initialized successfully")
        print(f"   Store: {shopify.store_url}")
        print(f"   API Version: {shopify.api_version}")

        # List existing products
        products = shopify.list_products(limit=5)
        print(f"\n📦 Found {len(products)} products in store")
        for p in products[:3]:
            print(f"   - {p['title']} (${p['variants'][0]['price']})")

    except ValueError as e:
        print(f"❌ Configuration error: {e}")
        print("   Set up your .env file with Shopify credentials")
    except Exception as e:
        print(f"❌ Error: {e}")
