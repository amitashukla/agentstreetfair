"""
Listing Agent Luna - Main Agent Implementation

This is the heart of your AI agent. Luna orchestrates the full pipeline:
Photo → Analysis → Pricing → Description → Shopify Listing

During the workshop, you'll implement the core methods that bring Luna to life.

Learning Goals:
- Understand agentic loops (perceive → reason → act)
- Orchestrate multiple AI tool calls
- Implement human-in-the-loop patterns
- Handle errors gracefully in production systems

Architecture inspired by Anthropic's Project Vend research.
"""

import os
import json
from typing import Dict, Optional, List
from pathlib import Path
import anthropic

from src.tools.image_analyzer import analyze_image
from src.tools.price_researcher import research_price
from src.tools.shopify_creator import ShopifyCreator


class ListingAgentLuna:
    """
    An AI agent that automates product listing creation for Shopify.

    Luna follows an agentic loop inspired by Project Vend:
    1. PERCEIVE: Analyze product photo using Claude vision
    2. REASON: Determine pricing and generate descriptions using Claude + tools
    3. ACT: Create Shopify draft listing (with human approval required)

    Key design decisions:
    - Autonomous for creative tasks (descriptions, titles)
    - Human-in-the-loop for financial decisions (final price approval)
    - Fail gracefully with helpful error messages
    - Log actions for transparency

    Usage:
        luna = ListingAgentLuna(anthropic_client, shopify_client)
        result = luna.create_listing_from_photo("path/to/product.jpg")
        print(f"Draft created: {result['preview_url']}")
    """

    def __init__(
        self,
        anthropic_client: anthropic.Anthropic,
        shopify_client: ShopifyCreator
    ):
        """
        Initialize Luna with required API clients.

        Args:
            anthropic_client: Initialized Anthropic client for Claude API
            shopify_client: Initialized ShopifyCreator for Shopify API
        """
        self.anthropic = anthropic_client
        self.shopify = shopify_client

        # Load configuration from environment
        self.auto_publish = os.getenv('LUNA_AUTO_PUBLISH', 'false').lower() == 'true'
        self.price_markup = float(os.getenv('LUNA_PRICE_MARKUP', '0.15'))
        self.max_description_length = int(os.getenv('LUNA_MAX_DESCRIPTION_LENGTH', '500'))
        self.workshop_mode = os.getenv('LUNA_WORKSHOP_MODE', 'true').lower() == 'true'

        if self.workshop_mode:
            print("🎓 Workshop mode enabled - extra logging and safety checks active")

    def create_listing_from_photo(self, image_path: str) -> Dict:
        """
        Main entry point: Create a complete Shopify listing from a product photo.

        This is the agentic loop in action! You'll implement this during Session 1.

        The loop:
        1. PERCEIVE: What is this product? (image analysis)
        2. REASON: How should we price and describe it? (AI + web search)
        3. ACT: Create the listing (Shopify API + human approval)

        Args:
            image_path: Path to product photo (JPEG or PNG)

        Returns:
            Dict with keys:
                - draft_id: Shopify product ID
                - preview_url: URL to review in Shopify admin
                - title: Generated product title
                - price: Final price
                - needs_approval: True (always requires human review)
                - product_info: Analysis results
                - pricing: Pricing research results

        Raises:
            FileNotFoundError: If image doesn't exist
            Exception: If any step in the pipeline fails

        TODO: Implement the full pipeline here!

        Implementation steps:
        1. Validate that image_path exists
        2. Call analyze_image() to extract product information
        3. Call research_price() to determine competitive pricing
        4. Call _generate_description() to create compelling copy
        5. Call _generate_title() for SEO-optimized title
        6. Apply price markup to researched price
        7. Use shopify_client.create_draft_listing() to create draft
        8. Return comprehensive result dict

        HINTS:
        - Check that the file exists before processing
        - Print progress messages so users know what Luna is doing
        - Handle errors at each step with helpful messages
        - Remember to apply markup: final_price = suggested_price * (1 + self.price_markup)
        - Always create as draft (status='draft') for human review
        """

        print("🤖 Luna starting analysis...")

        # TODO: Your implementation here!

        # HINT: Start with validation
        if not Path(image_path).exists():
            raise FileNotFoundError(f"Image not found: {image_path}")

        # HINT: Step 1 - Perceive (analyze the image)
        print("👁️  Analyzing product photo...")
        # product_info = analyze_image(image_path, self.anthropic)

        # HINT: Step 2a - Reason (research pricing)
        print("💰 Researching competitive pricing...")
        # pricing = research_price(product_info, self.anthropic)

        # HINT: Step 2b - Reason (generate description)
        print("✍️  Generating product description...")
        # description = self._generate_description(product_info, pricing)

        # HINT: Step 2c - Reason (generate title)
        print("🏷️  Creating SEO-optimized title...")
        # title = self._generate_title(product_info)

        # HINT: Step 3 - Act (create listing)
        print("🏪 Creating Shopify draft listing...")
        # Apply markup to suggested price
        # final_price = pricing['suggested_price'] * (1 + self.price_markup)

        # Create draft via Shopify API
        # draft_result = self.shopify.create_draft_listing(
        #     title=title,
        #     description=description,
        #     price=final_price,
        #     image_path=image_path,
        #     product_type=product_info.get('product_type'),
        #     tags=product_info.get('style_keywords', [])
        # )

        # HINT: Return comprehensive results
        # return {
        #     "draft_id": draft_result['id'],
        #     "preview_url": draft_result['preview_url'],
        #     "title": title,
        #     "price": final_price,
        #     "needs_approval": True,
        #     "product_info": product_info,
        #     "pricing": pricing
        # }

        # REMOVE THIS LINE when you implement:
        raise NotImplementedError(
            "create_listing_from_photo() not yet implemented!\n"
            "Follow the TODO comments above to build the agentic loop."
        )

    def _generate_description(self, product_info: Dict, pricing: Dict) -> str:
        """
        Generate compelling product description using Claude.

        This demonstrates using Claude for creative, unstructured tasks.
        Unlike pricing (which needs research), descriptions benefit from
        Claude's language capabilities alone.

        TODO: Implement this method during Session 1

        Strategy:
        1. Load the description template from src/prompts/description_template.txt
        2. Fill in the template with product_info details
        3. Include pricing context for value positioning
        4. Use Claude to generate polished copy
        5. Validate length doesn't exceed max_description_length
        6. Return formatted description (plain text or HTML)

        Args:
            product_info: Dict from analyze_image() with keys:
                - product_type: "pendant necklace", "stud earrings", etc.
                - materials: List of materials
                - colors: List of colors
                - style_keywords: List of style descriptors
                - estimated_size: Size description
            pricing: Dict from research_price() with keys:
                - suggested_price: Recommended price
                - price_range: {low, high} for context
                - reasoning: Why this price makes sense

        Returns:
            String with product description (3-4 paragraphs, conversational)

        HINTS:
        - Load template: with open('src/prompts/description_template.txt') as f: template = f.read()
        - Format template with .format() or f-strings
        - Call Claude with formatted prompt
        - Check length and trim if needed
        - Consider adding HTML formatting for Shopify (<p> tags, <strong>, etc.)

        Example output:
            "This stunning turquoise pendant captures the essence of Southwestern
            artisan craftsmanship. Hand-set in sterling silver, the genuine
            turquoise stone displays rich blue-green hues that catch the light
            beautifully.

            Each piece is individually crafted, making subtle variations part of
            its unique character. The pendant measures approximately 1.5 inches
            and hangs from an 18-inch sterling silver chain.

            Perfect for layering or wearing solo, this necklace transitions
            effortlessly from casual to dressy. The timeless design appeals to
            lovers of bohemian, Southwestern, and artisan jewelry styles."
        """

        # TODO: Implement description generation

        # HINT: Load template
        # template_path = Path(__file__).parent.parent / 'prompts' / 'description_template.txt'
        # with open(template_path) as f:
        #     template = f.read()

        # HINT: Fill template with product data
        # prompt = template.format(
        #     product_type=product_info['product_type'],
        #     materials=', '.join(product_info['materials']),
        #     colors=', '.join(product_info['colors']),
        #     style_keywords=', '.join(product_info['style_keywords']),
        #     estimated_size=product_info['estimated_size'],
        #     price=pricing['suggested_price']
        # )

        # HINT: Call Claude
        # message = self.anthropic.messages.create(
        #     model="claude-sonnet-4-20250514",
        #     max_tokens=1500,
        #     messages=[{"role": "user", "content": prompt}]
        # )

        # HINT: Extract and validate result
        # description = message.content[0].text.strip()

        # HINT: Check length
        # if len(description) > self.max_description_length:
        #     description = description[:self.max_description_length] + "..."

        # return description

        # REMOVE THIS LINE when you implement:
        raise NotImplementedError(
            "_generate_description() not yet implemented!\n"
            "See TODO comments and hints above."
        )

    def _generate_title(self, product_info: Dict) -> str:
        """
        Generate SEO-friendly product title.

        Product titles are critical for search visibility and click-through rates.
        Good titles balance SEO keywords with natural language.

        TODO: Implement this method during Session 1

        Format: [Product Type] - [Key Feature] - [Material/Style]
        Example: "Turquoise Pendant Necklace - Southwestern Boho - Sterling Silver"

        Strategy:
        1. Load title template from src/prompts/title_template.txt
        2. Include product_info as context
        3. Use Claude to generate formatted title
        4. Validate length (under 70 characters for SEO)
        5. Ensure format matches pattern above
        6. Return clean title string

        Args:
            product_info: Dict from analyze_image()

        Returns:
            String with product title (max 70 chars)

        HINTS:
        - Load template similar to _generate_description()
        - Pass product_info as JSON context
        - Ask Claude to follow the format strictly
        - Validate character count
        - Consider title case formatting

        SEO best practices:
        - Put most important keywords first
        - Include material (silver, ceramic, brass)
        - Include style (boho, minimalist, modern)
        - Stay under 70 characters
        - Use natural language, not keyword stuffing
        """

        # TODO: Implement title generation

        # HINT: Similar structure to _generate_description()
        # template_path = Path(__file__).parent.parent / 'prompts' / 'title_template.txt'
        # with open(template_path) as f:
        #     template = f.read()

        # prompt = template.format(
        #     product_info=json.dumps(product_info, indent=2)
        # )

        # message = self.anthropic.messages.create(
        #     model="claude-sonnet-4-20250514",
        #     max_tokens=100,
        #     messages=[{"role": "user", "content": prompt}]
        # )

        # title = message.content[0].text.strip()

        # # Validate length
        # if len(title) > 70:
        #     print(f"⚠️  Warning: Title too long ({len(title)} chars), truncating...")
        #     title = title[:67] + "..."

        # return title

        # REMOVE THIS LINE when you implement:
        raise NotImplementedError(
            "_generate_title() not yet implemented!\n"
            "See TODO comments and hints above."
        )

    def review_and_publish(self, draft_id: str, auto_approve: bool = False) -> bool:
        """
        Human-in-the-loop: Review draft and decide whether to publish.

        This method is PROVIDED complete as a reference for the human approval pattern.

        Why human approval?
        - Prevents publishing incorrect pricing (learned from Project Vend!)
        - Allows quality checks on descriptions
        - Gives humans final say on brand voice
        - Creates accountability for business decisions

        Args:
            draft_id: Shopify product ID of draft listing
            auto_approve: If True, skip prompt and publish immediately

        Returns:
            True if published, False if saved as draft

        Example:
            >>> result = luna.create_listing_from_photo("bracelet.jpg")
            >>> luna.review_and_publish(result['draft_id'])
            📝 Draft created: 1234567890
            Visit your Shopify admin to review: https://yourstore.myshopify.com/admin/products/1234567890

            Publish this listing? (y/n): y
            ✅ Published!
        """
        print(f"\n📝 Draft created: {draft_id}")
        print(f"   Preview: https://{self.shopify.store_url}/admin/products/{draft_id}")

        if self.auto_publish or auto_approve:
            if self.workshop_mode:
                print("⚠️  AUTO_PUBLISH enabled - would publish automatically")
                print("   (In workshop mode, we're keeping as draft for safety)")
                return False
            else:
                print("⚠️  AUTO_PUBLISH enabled - publishing automatically")
                return self.shopify.publish_draft(draft_id)

        print("\n🛑 Review the listing in Shopify admin before publishing.")
        print("   Check:")
        print("   - Is the price reasonable?")
        print("   - Is the description accurate?")
        print("   - Does the title make sense?")

        response = input("\nPublish this listing? (y/n): ").strip().lower()

        if response == 'y':
            success = self.shopify.publish_draft(draft_id)
            if success:
                print("✅ Published! Listing is now live in your store.")
            else:
                print("❌ Publishing failed. Check Shopify admin for details.")
            return success
        else:
            print("📝 Draft saved for later review.")
            print(f"   You can publish it manually from the Shopify admin.")
            return False

    def batch_create_listings(self, image_directory: str) -> List[Dict]:
        """
        Process multiple product images in batch.

        This method is PROVIDED complete as an example of batch processing.

        Args:
            image_directory: Path to directory containing product images

        Returns:
            List of result dicts (one per image)

        Example:
            >>> results = luna.batch_create_listings("data/my_products/")
            >>> print(f"Created {len(results)} draft listings")
        """
        image_dir = Path(image_directory)
        if not image_dir.is_dir():
            raise ValueError(f"Not a directory: {image_directory}")

        # Find all image files
        image_extensions = {'.jpg', '.jpeg', '.png'}
        image_files = [
            f for f in image_dir.iterdir()
            if f.suffix.lower() in image_extensions
        ]

        if not image_files:
            print(f"⚠️  No image files found in {image_directory}")
            return []

        print(f"📦 Processing {len(image_files)} images...")

        results = []
        for i, image_path in enumerate(image_files, 1):
            print(f"\n[{i}/{len(image_files)}] {image_path.name}")
            try:
                result = self.create_listing_from_photo(str(image_path))
                results.append({
                    "success": True,
                    "image": str(image_path),
                    "result": result
                })
                print(f"✅ Draft created: {result['preview_url']}")
            except Exception as e:
                results.append({
                    "success": False,
                    "image": str(image_path),
                    "error": str(e)
                })
                print(f"❌ Failed: {e}")

        # Summary
        success_count = sum(1 for r in results if r['success'])
        print(f"\n{'='*60}")
        print(f"Batch complete: {success_count}/{len(results)} successful")
        print(f"{'='*60}")

        return results


# Example usage for development/testing
if __name__ == "__main__":
    """
    Test Luna's implementation.

    Usage:
        python -m src.agent.luna
    """
    import sys
    from dotenv import load_dotenv

    load_dotenv()

    print("🤖 Testing Listing Agent Luna\n")

    try:
        # Initialize clients
        anthropic_client = anthropic.Anthropic(api_key=os.getenv('ANTHROPIC_API_KEY'))
        shopify_client = ShopifyCreator()
        luna = ListingAgentLuna(anthropic_client, shopify_client)

        print("✅ Luna initialized successfully\n")

        # Test with sample image
        sample_image = "data/sample_products/silver_pendant.jpg"
        if Path(sample_image).exists():
            print(f"Testing with: {sample_image}\n")
            result = luna.create_listing_from_photo(sample_image)
            print(f"\n✅ Success! Draft ID: {result['draft_id']}")
            print(f"   Preview: {result['preview_url']}")
        else:
            print(f"⚠️  Sample image not found: {sample_image}")
            print("   Add sample images to data/sample_products/ to test")

    except NotImplementedError as e:
        print(f"📝 {e}")
        print("\n   Implement the TODO methods to make Luna work!")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)
