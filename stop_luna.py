#!/usr/bin/env python3
"""
Emergency Stop for Luna

Use this during Session 2 if Luna starts behaving unexpectedly.
This will help you quickly understand what's happening.

Usage:
    python stop_luna.py

What this does:
- Shows recent Shopify drafts created
- Reminds you that drafts are NOT published
- Provides options to clean up test listings
- Logs the incident for your retrospective
"""

import os
import sys
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv
from src.tools.shopify_creator import ShopifyCreator

# Colors
class Colors:
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    BOLD = '\033[1m'
    END = '\033[0m'


def main():
    """Emergency stop procedure"""
    print(f"\n{Colors.BOLD}{Colors.RED}")
    print("╔════════════════════════════════════════════════════════════╗")
    print("║                                                            ║")
    print("║                 🛑 LUNA EMERGENCY STOP 🛑                  ║")
    print("║                                                            ║")
    print("╚════════════════════════════════════════════════════════════╝")
    print(f"{Colors.END}\n")

    print(f"{Colors.BOLD}What happened?{Colors.END}")
    print("This script helps you understand Luna's current state and take action.\n")

    # Load environment
    load_dotenv()

    try:
        shopify = ShopifyCreator()
        print(f"{Colors.GREEN}✅ Connected to Shopify: {shopify.store_url}{Colors.END}\n")
    except Exception as e:
        print(f"{Colors.RED}❌ Could not connect to Shopify: {e}{Colors.END}")
        sys.exit(1)

    # Check recent drafts
    print(f"{Colors.BOLD}Checking recent draft listings...{Colors.END}\n")

    try:
        all_products = shopify.list_products(limit=50, status="any")
        drafts = [p for p in all_products if p['status'] == 'draft']
        active = [p for p in all_products if p['status'] == 'active']

        print(f"📊 Store Status:")
        print(f"   Draft listings: {len(drafts)}")
        print(f"   Active listings: {len(active)}")
        print()

        if len(drafts) > 0:
            print(f"{Colors.BOLD}Recent drafts (not published):{Colors.END}")
            for draft in drafts[:10]:
                price = draft['variants'][0]['price'] if draft['variants'] else 'N/A'
                print(f"   • {draft['title']}")
                print(f"     Price: ${price} | ID: {draft['id']}")
            print()

        if len(active) > 0:
            print(f"{Colors.BOLD}Active listings (published):{Colors.END}")
            for product in active[:5]:
                price = product['variants'][0]['price'] if product['variants'] else 'N/A'
                print(f"   • {product['title']} (${price})")
            print()

    except Exception as e:
        print(f"{Colors.RED}Error checking products: {e}{Colors.END}\n")

    # Reminder about drafts
    print(f"{Colors.BOLD}{Colors.BLUE}Important Reminder:{Colors.END}")
    print(f"{Colors.BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Colors.END}")
    print(f"{Colors.BOLD}Draft listings are NOT visible to customers.{Colors.END}")
    print(f"They only become visible after you manually publish them.")
    print(f"Luna creates all listings as drafts by design (human-in-the-loop).")
    print(f"{Colors.BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Colors.END}\n")

    # Log incident
    print(f"{Colors.BOLD}What went wrong?{Colors.END}")
    issue = input("Describe the issue (for your retrospective): ").strip()

    if issue:
        log_incident(issue)
        print(f"\n{Colors.GREEN}✅ Incident logged to docs/observations.md{Colors.END}")
        print(f"   Review this during your retrospective!\n")

    # Cleanup options
    print(f"{Colors.BOLD}What would you like to do?{Colors.END}")
    print(f"  1. Nothing - just checking status")
    print(f"  2. Delete all draft listings (clean slate)")
    print(f"  3. Exit and review manually in Shopify admin")

    choice = input("\nChoice (1-3): ").strip()

    if choice == "2":
        confirm = input(f"\n{Colors.RED}⚠️  Delete ALL {len(drafts)} draft listings? (yes/no): {Colors.END}").strip().lower()
        if confirm == "yes":
            print(f"\n{Colors.YELLOW}Deleting drafts...{Colors.END}")
            deleted = 0
            for draft in drafts:
                try:
                    shopify.delete_product(draft['id'])
                    deleted += 1
                    print(f"  ✓ Deleted: {draft['title']}")
                except Exception as e:
                    print(f"  ✗ Failed to delete {draft['id']}: {e}")
            print(f"\n{Colors.GREEN}✅ Deleted {deleted}/{len(drafts)} drafts{Colors.END}\n")
        else:
            print(f"\n{Colors.YELLOW}Cancelled - no drafts deleted{Colors.END}\n")
    elif choice == "3":
        print(f"\n{Colors.BLUE}Opening Shopify admin...{Colors.END}")
        print(f"Visit: https://{shopify.store_url}/admin/products\n")
    else:
        print(f"\n{Colors.GREEN}No action taken{Colors.END}\n")

    # Next steps
    print(f"{Colors.BOLD}Next Steps:{Colors.END}")
    print(f"  1. Review what happened with your team")
    print(f"  2. Check docs/observations.md for your logged incident")
    print(f"  3. Decide if you want to:")
    print(f"     - Adjust Luna's configuration (.env)")
    print(f"     - Modify Luna's prompts (src/prompts/)")
    print(f"     - Add safety checks (src/agent/luna.py)")
    print(f"  4. Remember: This is learning! Document everything!")
    print()


def log_incident(issue: str):
    """Log incident to observations file"""
    obs_file = Path("docs/observations.md")

    if not obs_file.exists():
        # Create template
        obs_file.write_text("""# Session 2: Luna Observations

Document interesting behaviors, failures, and learnings here.

## Incidents

""")

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"\n### {timestamp}\n\n{issue}\n\n---\n"

    with open(obs_file, 'a') as f:
        f.write(entry)


if __name__ == '__main__':
    main()
