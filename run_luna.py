#!/usr/bin/env python3
"""
Main executable for Listing Agent Luna

This is the primary way to run Luna from the command line.

Usage:
    # Process single image
    python run_luna.py --image path/to/product.jpg

    # Process all images in directory
    python run_luna.py --batch data/my_products/

    # With auto-publish (not recommended for workshop!)
    LUNA_AUTO_PUBLISH=true python run_luna.py --image product.jpg
"""

import argparse
import os
import sys
from pathlib import Path
from dotenv import load_dotenv
import anthropic

# Add src to path so we can import our modules
sys.path.insert(0, str(Path(__file__).parent))

from src.agent.luna import ListingAgentLuna
from src.tools.shopify_creator import ShopifyCreator


def main():
    """Main entry point for Luna CLI"""
    # Load environment variables from .env
    load_dotenv()

    # Parse command line arguments
    parser = argparse.ArgumentParser(
        description='Run Listing Agent Luna - AI agent for creating Shopify listings',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python run_luna.py --image data/sample_products/silver_pendant.jpg
  python run_luna.py --batch data/my_products/
  python run_luna.py --image product.jpg --verbose

For workshop help, see docs/setup_guide.md
        """
    )

    parser.add_argument(
        '--image',
        type=str,
        help='Path to single product image'
    )

    parser.add_argument(
        '--batch',
        type=str,
        help='Path to directory of images to process in batch'
    )

    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Enable verbose output'
    )

    args = parser.parse_args()

    # Validate arguments
    if not args.image and not args.batch:
        print("❌ Error: Provide either --image or --batch")
        print()
        parser.print_help()
        sys.exit(1)

    if args.image and args.batch:
        print("❌ Error: Provide only one of --image or --batch, not both")
        sys.exit(1)

    # Print banner
    print_banner()

    # Initialize Luna
    print("🤖 Initializing Listing Agent Luna...")
    try:
        anthropic_client = anthropic.Anthropic(api_key=os.getenv('ANTHROPIC_API_KEY'))
        shopify_client = ShopifyCreator()
        luna = ListingAgentLuna(anthropic_client, shopify_client)
        print("✅ Luna initialized successfully\n")
    except ValueError as e:
        print(f"❌ Configuration error: {e}")
        print("\n💡 Hints:")
        print("   - Check that your .env file exists")
        print("   - Verify ANTHROPIC_API_KEY is set")
        print("   - Verify SHOPIFY_STORE_URL and SHOPIFY_ACCESS_TOKEN are set")
        print("   - Run: python verify_setup.py")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Initialization failed: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)

    # Process image(s)
    try:
        if args.image:
            process_single_image(luna, args.image, args.verbose)
        else:
            process_batch(luna, args.batch, args.verbose)
    except KeyboardInterrupt:
        print("\n\n⚠️  Interrupted by user. Exiting...")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)


def print_banner():
    """Print Luna welcome banner"""
    banner = """
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║              🤖 LISTING AGENT LUNA 🌙                    ║
║                                                          ║
║      AI-Powered Shopify Listing Creation                ║
║      From Product Photos to Perfect Listings            ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
"""
    print(banner)


def process_single_image(luna: ListingAgentLuna, image_path: str, verbose: bool = False):
    """
    Process a single product image

    Args:
        luna: Initialized ListingAgentLuna instance
        image_path: Path to product image
        verbose: Enable verbose output
    """
    # Validate image exists
    if not os.path.exists(image_path):
        print(f"❌ Error: Image not found: {image_path}")
        sys.exit(1)

    # Print what we're doing
    print(f"📸 Processing: {image_path}")
    print("=" * 60)
    print()

    try:
        # Run Luna!
        result = luna.create_listing_from_photo(image_path)

        # Print success
        print("\n" + "=" * 60)
        print("✅ SUCCESS!")
        print("=" * 60)
        print(f"\n📝 Draft Listing Created")
        print(f"   ID: {result['draft_id']}")
        print(f"   Title: {result['title']}")
        print(f"   Price: ${result['price']:.2f}")
        print(f"\n🔗 Preview URL:")
        print(f"   {result['preview_url']}")

        print(f"\n🛑 IMPORTANT: Listing created as DRAFT")
        print(f"   → Review in Shopify admin before publishing")
        print(f"   → Check that price, description, and title are accurate")
        print(f"   → Luna learns from your edits!")

        # Verbose output
        if verbose:
            print(f"\n📊 Detailed Results:")
            print(f"\nProduct Analysis:")
            print(f"   Type: {result['product_info']['product_type']}")
            print(f"   Materials: {', '.join(result['product_info']['materials'])}")
            print(f"   Style: {', '.join(result['product_info']['style_keywords'][:3])}")

            print(f"\nPricing Research:")
            print(f"   Suggested: ${result['pricing']['suggested_price']:.2f}")
            print(f"   Range: ${result['pricing']['price_range']['low']:.2f} - ${result['pricing']['price_range']['high']:.2f}")
            print(f"   Final (with markup): ${result['price']:.2f}")
            print(f"   Reasoning: {result['pricing']['reasoning'][:150]}...")

        print()

    except NotImplementedError as e:
        print(f"\n❌ Luna is not fully implemented yet!")
        print(f"\n{e}")
        print(f"\n💡 Next steps:")
        print(f"   1. Open src/agent/luna.py")
        print(f"   2. Follow the TODO comments")
        print(f"   3. Implement the missing methods")
        print(f"   4. Run tests: pytest tests/")
        sys.exit(1)

    except Exception as e:
        print(f"\n❌ Error creating listing: {e}")
        if verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)


def process_batch(luna: ListingAgentLuna, directory: str, verbose: bool = False):
    """
    Process all images in a directory

    Args:
        luna: Initialized ListingAgentLuna instance
        directory: Path to directory containing images
        verbose: Enable verbose output
    """
    # Validate directory exists
    if not os.path.isdir(directory):
        print(f"❌ Error: Directory not found: {directory}")
        sys.exit(1)

    # Find all image files
    image_extensions = {'.jpg', '.jpeg', '.png', '.JPG', '.JPEG', '.PNG'}
    images = [
        os.path.join(directory, f)
        for f in os.listdir(directory)
        if Path(f).suffix in image_extensions
    ]

    if not images:
        print(f"❌ No images found in {directory}")
        print(f"   Looking for: {', '.join(image_extensions)}")
        sys.exit(1)

    # Process batch
    print(f"📦 Found {len(images)} images to process")
    print("=" * 60)
    print()

    results = []
    for i, image_path in enumerate(images, 1):
        print(f"\n{'─' * 60}")
        print(f"[{i}/{len(images)}] Processing: {os.path.basename(image_path)}")
        print(f"{'─' * 60}\n")

        try:
            result = luna.create_listing_from_photo(image_path)
            results.append({
                "image": image_path,
                "success": True,
                "result": result
            })
            print(f"✅ Draft created: {result['title']}")
            print(f"   Price: ${result['price']:.2f}")
            print(f"   ID: {result['draft_id']}")

        except Exception as e:
            results.append({
                "image": image_path,
                "success": False,
                "error": str(e)
            })
            print(f"❌ Failed: {e}")

        # Small delay between items to be respectful of APIs
        if i < len(images):
            import time
            time.sleep(1)

    # Print summary
    print("\n" + "=" * 60)
    print("BATCH PROCESSING SUMMARY")
    print("=" * 60)

    success_count = sum(1 for r in results if r['success'])
    print(f"\n✅ Successful: {success_count}/{len(results)}")
    print(f"❌ Failed: {len(results) - success_count}/{len(results)}")

    if success_count > 0:
        print(f"\n📝 Created drafts:")
        for r in results:
            if r['success']:
                basename = os.path.basename(r['image'])
                title = r['result']['title']
                price = r['result']['price']
                preview = r['result']['preview_url']
                print(f"\n  {basename}")
                print(f"    → {title}")
                print(f"    → ${price:.2f}")
                print(f"    → {preview}")

    if len(results) - success_count > 0:
        print(f"\n❌ Failed images:")
        for r in results:
            if not r['success']:
                basename = os.path.basename(r['image'])
                error = r['error'][:100]
                print(f"  {basename}: {error}")

    print(f"\n🛑 Remember: All listings are DRAFTS")
    print(f"   Review in Shopify admin before publishing!")
    print()


if __name__ == '__main__':
    main()
