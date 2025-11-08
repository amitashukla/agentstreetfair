#!/usr/bin/env python3
"""
Pre-Demo Checklist for Session 2

Run this before the live marketplace demo to ensure everything is ready.
This checks that Luna is working, your products are ready, and Shopify is set up.

Usage:
    python pre_demo_checklist.py
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv
import anthropic
from src.tools.shopify_creator import ShopifyCreator

# Colors for terminal output
class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    BOLD = '\033[1m'
    END = '\033[0m'


def print_header(text):
    """Print a section header"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*60}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{text}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'='*60}{Colors.END}\n")


def print_check(message, passed, details=None):
    """Print a checklist item"""
    if passed:
        print(f"{Colors.GREEN}✅{Colors.END} {message}")
        if details:
            print(f"   {Colors.GREEN}→{Colors.END} {details}")
        return True
    else:
        print(f"{Colors.RED}❌{Colors.END} {message}")
        if details:
            print(f"   {Colors.YELLOW}→{Colors.END} {details}")
        return False


def check_luna_implementation():
    """Check that Luna is implemented"""
    print_header("1. Luna Implementation Status")

    try:
        load_dotenv()
        anthropic_client = anthropic.Anthropic(api_key=os.getenv('ANTHROPIC_API_KEY'))
        shopify_client = ShopifyCreator()

        from src.agent.luna import ListingAgentLuna
        luna = ListingAgentLuna(anthropic_client, shopify_client)

        # Try to call a method to see if it's implemented
        sample_image = "data/sample_products/silver_pendant.jpg"
        if Path(sample_image).exists():
            try:
                # This will fail if not implemented
                result = luna.create_listing_from_photo(sample_image)
                print_check("Luna core implementation", True, "Successfully created test listing")
                # Clean up
                try:
                    shopify_client.delete_product(result['draft_id'])
                except:
                    pass
                return True
            except NotImplementedError:
                print_check("Luna core implementation", False, "Methods not yet implemented - complete Session 1 work")
                return False
        else:
            print_check("Luna core implementation", False, "Sample images missing")
            return False

    except Exception as e:
        print_check("Luna initialization", False, str(e))
        return False


def check_product_photos():
    """Check that you have product photos ready"""
    print_header("2. Product Photos Ready")

    my_products_dir = Path("data/my_products")
    image_extensions = {'.jpg', '.jpeg', '.png'}

    images = [
        f for f in my_products_dir.iterdir()
        if f.suffix.lower() in image_extensions
    ]

    if len(images) == 0:
        print_check("Product photos", False,
                   "Add your product photos to data/my_products/ before the demo")
        return False
    elif len(images) < 3:
        print_check("Product photos", True,
                   f"Found {len(images)} images (3-5 recommended for demo)")
        return True
    else:
        print_check("Product photos", True,
                   f"Found {len(images)} images - great!")
        for img in images[:5]:
            print(f"      • {img.name}")
        return True


def check_shopify_store():
    """Check Shopify store is accessible"""
    print_header("3. Shopify Store Status")

    try:
        load_dotenv()
        shopify = ShopifyCreator()

        # List products to verify connection
        products = shopify.list_products(limit=5)

        print_check("Shopify connection", True,
                   f"Connected to {shopify.store_url}")

        draft_count = len([p for p in products if p['status'] == 'draft'])
        print_check("Store ready", True,
                   f"Found {len(products)} products ({draft_count} drafts)")

        return True

    except Exception as e:
        print_check("Shopify connection", False, str(e))
        return False


def check_workshop_config():
    """Check workshop configuration"""
    print_header("4. Workshop Configuration")

    load_dotenv()

    # Check workshop mode
    workshop_mode = os.getenv('LUNA_WORKSHOP_MODE', 'true').lower() == 'true'
    print_check("Workshop mode enabled", workshop_mode,
               "Safety checks active" if workshop_mode else "⚠️  Safety checks disabled")

    # Check auto-publish is OFF
    auto_publish = os.getenv('LUNA_AUTO_PUBLISH', 'false').lower() == 'true'
    if auto_publish:
        print_check("Auto-publish disabled", False,
                   "⚠️  Turn off LUNA_AUTO_PUBLISH for demo safety!")
        return False
    else:
        print_check("Auto-publish disabled", True,
                   "Listings will require human approval")

    # Check markup
    markup = float(os.getenv('LUNA_PRICE_MARKUP', '0.15'))
    print_check("Price markup configured", True,
               f"{markup*100}% markup on researched prices")

    return not auto_publish


def check_team_readiness():
    """Check team worksheets"""
    print_header("5. Team Preparation")

    arch_file = Path("docs/agent_architecture.md")
    if arch_file.exists():
        # Check if it's been filled out
        content = arch_file.read_text()
        if "_______________" in content:
            print_check("Architecture worksheet", False,
                       "Complete docs/agent_architecture.md with your team")
            return False
        else:
            print_check("Architecture worksheet", True,
                       "Team design documented")
            return True
    else:
        print_check("Architecture worksheet", False, "Template missing")
        return False


def main():
    """Run all checks"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}")
    print("╔════════════════════════════════════════════════════════════╗")
    print("║                                                            ║")
    print("║         SESSION 2: PRE-DEMO READINESS CHECK 🚀             ║")
    print("║                                                            ║")
    print("╚════════════════════════════════════════════════════════════╝")
    print(f"{Colors.END}")

    checks = [
        check_luna_implementation,
        check_product_photos,
        check_shopify_store,
        check_workshop_config,
        check_team_readiness
    ]

    results = []
    for check_func in checks:
        try:
            results.append(check_func())
        except Exception as e:
            print(f"{Colors.RED}❌ Check failed: {e}{Colors.END}")
            results.append(False)

    # Summary
    print_header("Summary")

    passed = sum(results)
    total = len(results)

    if all(results):
        print(f"{Colors.GREEN}{Colors.BOLD}🎉 All checks passed! You're ready for the demo!{Colors.END}\n")
        print(f"{Colors.BOLD}Demo Day Checklist:{Colors.END}")
        print(f"  ☐ Take photos of your actual products")
        print(f"  ☐ Test Luna on 1-2 products first")
        print(f"  ☐ Have your stop_luna.py ready (just in case!)")
        print(f"  ☐ Keep docs/observations.md open to document learnings")
        print(f"  ☐ Remember: Failures are data! Document them!")
        print(f"\n{Colors.GREEN}{Colors.BOLD}Good luck! 🚀{Colors.END}\n")
        sys.exit(0)
    else:
        print(f"{Colors.YELLOW}{Colors.BOLD}⚠️  {passed}/{total} checks passed{Colors.END}\n")
        print(f"{Colors.BOLD}Fix the issues above before the demo.{Colors.END}")
        print(f"\n{Colors.BOLD}Need help?{Colors.END}")
        print(f"  - Ask your team members")
        print(f"  - Check docs/troubleshooting.md")
        print(f"  - Ask facilitators")
        print()
        sys.exit(1)


if __name__ == '__main__':
    main()
