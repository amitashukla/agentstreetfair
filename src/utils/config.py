"""
Configuration utilities for Luna

Handles loading environment variables and configuration.
"""

import os
from pathlib import Path
from typing import Dict, Optional
from dotenv import load_dotenv


def load_config(env_file: Optional[str] = None) -> Dict[str, str]:
    """
    Load configuration from environment variables.

    Args:
        env_file: Optional path to .env file (defaults to .env in project root)

    Returns:
        Dict with configuration values

    Example:
        >>> config = load_config()
        >>> api_key = config['ANTHROPIC_API_KEY']
    """
    # Determine .env path
    if env_file:
        env_path = Path(env_file)
    else:
        # Look for .env in project root
        current = Path(__file__).parent
        while current.parent != current:
            env_path = current / '.env'
            if env_path.exists():
                break
            current = current.parent
        else:
            env_path = Path('.env')

    # Load environment variables
    if env_path.exists():
        load_dotenv(env_path)

    # Return config dict
    config = {
        # Anthropic API
        'ANTHROPIC_API_KEY': os.getenv('ANTHROPIC_API_KEY', ''),

        # Shopify API
        'SHOPIFY_STORE_URL': os.getenv('SHOPIFY_STORE_URL', ''),
        'SHOPIFY_ACCESS_TOKEN': os.getenv('SHOPIFY_ACCESS_TOKEN', ''),
        'SHOPIFY_API_VERSION': os.getenv('SHOPIFY_API_VERSION', '2024-01'),

        # Luna behavior
        'LUNA_AUTO_PUBLISH': os.getenv('LUNA_AUTO_PUBLISH', 'false'),
        'LUNA_PRICE_MARKUP': os.getenv('LUNA_PRICE_MARKUP', '0.15'),
        'LUNA_MAX_DESCRIPTION_LENGTH': os.getenv('LUNA_MAX_DESCRIPTION_LENGTH', '500'),
        'LUNA_WORKSHOP_MODE': os.getenv('LUNA_WORKSHOP_MODE', 'true'),
    }

    return config


def validate_config(config: Dict[str, str]) -> bool:
    """
    Validate that required configuration is present.

    Args:
        config: Configuration dict from load_config()

    Returns:
        True if valid, False otherwise
    """
    required = [
        'ANTHROPIC_API_KEY',
        'SHOPIFY_STORE_URL',
        'SHOPIFY_ACCESS_TOKEN'
    ]

    for key in required:
        if not config.get(key):
            print(f"❌ Missing required config: {key}")
            return False

    return True


if __name__ == "__main__":
    """Test configuration loading"""
    print("🔧 Testing configuration loading...\n")

    config = load_config()

    print("Loaded configuration:")
    for key, value in config.items():
        # Mask sensitive values
        if 'KEY' in key or 'TOKEN' in key:
            display_value = value[:10] + '...' if value else '(not set)'
        else:
            display_value = value if value else '(not set)'

        print(f"  {key}: {display_value}")

    print()
    if validate_config(config):
        print("✅ Configuration is valid")
    else:
        print("❌ Configuration is incomplete")
        print("   Run: cp .env.example .env")
        print("   Then edit .env with your credentials")
