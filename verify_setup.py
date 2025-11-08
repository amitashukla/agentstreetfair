#!/usr/bin/env python3
"""
Pre-Workshop Setup Verification Script

Run this script before the workshop to ensure all dependencies,
API credentials, and sample data are correctly configured.

Usage:
    python verify_setup.py
"""

import sys
import os
from pathlib import Path
import importlib.util

# Colors for terminal output
class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    BOLD = '\033[1m'
    END = '\033[0m'

def print_check(message, passed, error_msg=None):
    """Print a checklist item with status"""
    if passed:
        print(f"{Colors.GREEN}✅{Colors.END} {message}")
        return True
    else:
        print(f"{Colors.RED}❌{Colors.END} {message}")
        if error_msg:
            print(f"   {Colors.YELLOW}→ {error_msg}{Colors.END}")
        return False

def check_python_version():
    """Verify Python 3.11+ is installed"""
    version = sys.version_info
    if version.major >= 3 and version.minor >= 11:
        return print_check(
            f"Python {version.major}.{version.minor}.{version.micro} detected",
            True
        )
    else:
        return print_check(
            "Python version check",
            False,
            f"Found Python {version.major}.{version.minor}, but 3.11+ required. Install from python.org"
        )

def check_dependencies():
    """Verify all required packages are installed"""
    required_packages = {
        'anthropic': 'anthropic',
        'dotenv': 'python-dotenv',
        'requests': 'requests',
        'PIL': 'Pillow',
        'pytest': 'pytest'
    }

    all_installed = True
    for import_name, package_name in required_packages.items():
        spec = importlib.util.find_spec(import_name)
        if spec is not None:
            print_check(f"{package_name} installed", True)
        else:
            print_check(
                f"{package_name} installed",
                False,
                f"Run: pip install {package_name}"
            )
            all_installed = False

    return all_installed

def check_env_file():
    """Verify .env file exists and has required variables"""
    env_path = Path('.env')

    if not env_path.exists():
        return print_check(
            ".env file exists",
            False,
            "Run: cp .env.example .env, then edit with your API keys"
        )

    print_check(".env file exists", True)

    # Load environment variables
    from dotenv import load_dotenv
    load_dotenv()

    required_vars = [
        'ANTHROPIC_API_KEY',
        'SHOPIFY_STORE_URL',
        'SHOPIFY_ACCESS_TOKEN'
    ]

    all_set = True
    for var in required_vars:
        value = os.getenv(var)
        if value and value != f"{var.lower().replace('_', '-')}-here" and not value.endswith('-here'):
            print_check(f"{var} configured", True)
        else:
            print_check(
                f"{var} configured",
                False,
                f"Edit .env and add your {var}"
            )
            all_set = False

    return all_set

def check_anthropic_api():
    """Test Anthropic API connection"""
    try:
        from dotenv import load_dotenv
        load_dotenv()

        import anthropic

        api_key = os.getenv('ANTHROPIC_API_KEY')
        if not api_key or api_key.startswith('sk-ant-your'):
            return print_check(
                "Anthropic API connection",
                False,
                "Set valid ANTHROPIC_API_KEY in .env"
            )

        client = anthropic.Anthropic(api_key=api_key)

        # Make a minimal test call
        message = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=10,
            messages=[{"role": "user", "content": "Hi"}]
        )

        return print_check("Anthropic API connection successful", True)

    except ImportError:
        return print_check(
            "Anthropic API connection",
            False,
            "Install anthropic package first"
        )
    except anthropic.AuthenticationError:
        return print_check(
            "Anthropic API connection",
            False,
            "Invalid API key. Check your ANTHROPIC_API_KEY in .env"
        )
    except Exception as e:
        return print_check(
            "Anthropic API connection",
            False,
            f"Error: {str(e)}"
        )

def check_shopify_api():
    """Test Shopify API connection"""
    try:
        from dotenv import load_dotenv
        load_dotenv()

        import requests

        store_url = os.getenv('SHOPIFY_STORE_URL')
        access_token = os.getenv('SHOPIFY_ACCESS_TOKEN')
        api_version = os.getenv('SHOPIFY_API_VERSION', '2024-01')

        if not store_url or 'your-store' in store_url:
            return print_check(
                "Shopify API connection",
                False,
                "Set valid SHOPIFY_STORE_URL in .env"
            )

        if not access_token or 'your-token' in access_token:
            return print_check(
                "Shopify API connection",
                False,
                "Set valid SHOPIFY_ACCESS_TOKEN in .env"
            )

        # Test API connection with shop endpoint
        url = f"https://{store_url}/admin/api/{api_version}/shop.json"
        headers = {
            "X-Shopify-Access-Token": access_token,
            "Content-Type": "application/json"
        }

        response = requests.get(url, headers=headers, timeout=10)

        if response.status_code == 200:
            shop_data = response.json()
            shop_name = shop_data.get('shop', {}).get('name', 'Unknown')
            return print_check(
                f"Shopify API connection successful (Store: {shop_name})",
                True
            )
        elif response.status_code == 401:
            return print_check(
                "Shopify API connection",
                False,
                "Invalid access token. Check SHOPIFY_ACCESS_TOKEN in .env"
            )
        else:
            return print_check(
                "Shopify API connection",
                False,
                f"API returned status {response.status_code}"
            )

    except ImportError:
        return print_check(
            "Shopify API connection",
            False,
            "Install requests package first"
        )
    except requests.exceptions.Timeout:
        return print_check(
            "Shopify API connection",
            False,
            "Connection timeout. Check your internet connection"
        )
    except Exception as e:
        return print_check(
            "Shopify API connection",
            False,
            f"Error: {str(e)}"
        )

def check_sample_data():
    """Verify sample product images exist"""
    sample_dir = Path('data/sample_products')

    if not sample_dir.exists():
        return print_check(
            "Sample product directory exists",
            False,
            "Sample data missing. Re-clone repository or download sample images"
        )

    print_check("Sample product directory exists", True)

    expected_files = [
        'silver_pendant.jpg',
        'ceramic_earrings.jpg',
        'brass_bracelet.jpg',
        'product_details.json'
    ]

    all_present = True
    for filename in expected_files:
        file_path = sample_dir / filename
        if file_path.exists():
            print_check(f"  {filename} found", True)
        else:
            print_check(
                f"  {filename} found",
                False,
                "Sample file missing"
            )
            all_present = False

    return all_present

def check_directory_structure():
    """Verify all required directories exist"""
    required_dirs = [
        'src/agent',
        'src/tools',
        'src/prompts',
        'src/utils',
        'tests',
        'data/sample_products',
        'data/my_products',
        'docs',
        'examples'
    ]

    all_exist = True
    for dir_path in required_dirs:
        path = Path(dir_path)
        if path.exists():
            print_check(f"{dir_path}/ exists", True)
        else:
            print_check(
                f"{dir_path}/ exists",
                False,
                "Directory missing from repository"
            )
            all_exist = False

    return all_exist

def main():
    """Run all verification checks"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*60}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}Agent Street Fair - Setup Verification{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'='*60}{Colors.END}\n")

    checks = [
        ("Python Version", check_python_version),
        ("Dependencies", check_dependencies),
        ("Environment File", check_env_file),
        ("Anthropic API", check_anthropic_api),
        ("Shopify API", check_shopify_api),
        ("Sample Data", check_sample_data),
        ("Directory Structure", check_directory_structure),
    ]

    results = []
    for name, check_func in checks:
        print(f"\n{Colors.BOLD}Checking {name}:{Colors.END}")
        try:
            results.append(check_func())
        except Exception as e:
            print_check(
                name,
                False,
                f"Unexpected error: {str(e)}"
            )
            results.append(False)

    # Print summary
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*60}{Colors.END}")
    print(f"{Colors.BOLD}Summary{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'='*60}{Colors.END}\n")

    passed = sum(results)
    total = len(results)

    if all(results):
        print(f"{Colors.GREEN}{Colors.BOLD}🎉 All checks passed! You're ready for the workshop!{Colors.END}\n")
        print(f"{Colors.BOLD}Next steps:{Colors.END}")
        print(f"  1. Read docs/setup_guide.md for detailed instructions")
        print(f"  2. Review docs/architecture_overview.md to understand Luna's design")
        print(f"  3. Start implementing: open src/agent/luna.py")
        print(f"  4. Run tests as you build: pytest tests/ -v")
        print(f"\n{Colors.BOLD}Ready to build Luna? Let's go! 🚀{Colors.END}\n")
        sys.exit(0)
    else:
        print(f"{Colors.YELLOW}{Colors.BOLD}⚠️  {passed}/{total} checks passed{Colors.END}\n")
        print(f"{Colors.BOLD}Please fix the issues above before the workshop.{Colors.END}")
        print(f"\n{Colors.BOLD}Need help?{Colors.END}")
        print(f"  - Check docs/troubleshooting.md")
        print(f"  - Review docs/setup_guide.md")
        print(f"  - Ask workshop facilitators\n")
        sys.exit(1)

if __name__ == '__main__':
    main()
