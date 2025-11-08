"""
Image Analyzer - Product Photo Analysis using Claude Vision

This tool uses Claude's vision capabilities to extract structured information
from product photos. It's the "perceive" step in Luna's agentic loop.

Learning Goals:
- Use Claude's vision API for image analysis
- Prompt for structured JSON output
- Extract actionable data from unstructured images
- Handle base64 encoding for image uploads

Reference: https://docs.anthropic.com/claude/docs/vision
"""

import base64
import json
from typing import Dict
from pathlib import Path
import anthropic


def analyze_image(image_path: str, anthropic_client: anthropic.Anthropic) -> Dict:
    """
    Analyze a product photo and extract structured information.

    Uses Claude's vision API to identify product characteristics that are
    essential for creating a compelling listing:
    - Product type (e.g., "necklace", "earrings", "bracelet")
    - Materials (e.g., ["silver", "turquoise"])
    - Colors (list of main colors visible)
    - Style keywords (e.g., ["boho", "minimalist", "vintage"])
    - Estimated dimensions/size

    Why structured output?
    - Enables downstream processing (pricing, description generation)
    - Ensures consistent data format
    - Makes it easy to validate results

    TODO: Implement this function during Session 1

    Implementation steps:
    1. Load the image file and encode it as base64
    2. Construct a prompt that requests structured JSON output
    3. Call Claude's vision API with the image and prompt
    4. Parse the JSON response
    5. Validate that all required fields are present
    6. Return the structured data

    Args:
        image_path: Path to product photo (JPEG or PNG)
        anthropic_client: Initialized Anthropic client

    Returns:
        Dict with keys:
            - product_type: Specific type like "pendant necklace" or "stud earrings"
            - materials: List of materials (e.g., ["sterling silver", "turquoise"])
            - colors: List of main colors (e.g., ["silver", "turquoise blue"])
            - style_keywords: Descriptive style terms (e.g., ["southwestern", "handcrafted"])
            - estimated_size: Detailed size description

    Raises:
        FileNotFoundError: If image_path doesn't exist
        ValueError: If Claude returns invalid JSON or missing fields
        anthropic.APIError: If API call fails

    Example return value:
        {
            "product_type": "pendant necklace",
            "materials": ["sterling silver", "turquoise stone"],
            "colors": ["silver", "turquoise blue"],
            "style_keywords": ["southwestern", "handcrafted", "boho"],
            "estimated_size": "pendant: 1.5 inches, chain: 18 inches"
        }

    Example usage:
        >>> client = anthropic.Anthropic(api_key="...")
        >>> result = analyze_image("data/sample_products/silver_pendant.jpg", client)
        >>> print(result['product_type'])
        "pendant necklace"
    """

    # TODO: Implement image analysis

    # Step 1: Validate image exists
    if not Path(image_path).exists():
        raise FileNotFoundError(f"Image not found: {image_path}")

    # Step 2: Load and encode image as base64
    # HINT: Read file as binary, encode to base64, decode to string
    # with open(image_path, "rb") as image_file:
    #     image_data = base64.standard_b64encode(image_file.read()).decode("utf-8")

    # Step 3: Determine media type from file extension
    # HINT: Check file extension to set correct media_type
    # suffix = Path(image_path).suffix.lower()
    # if suffix in ['.jpg', '.jpeg']:
    #     media_type = "image/jpeg"
    # elif suffix == '.png':
    #     media_type = "image/png"
    # else:
    #     raise ValueError(f"Unsupported image format: {suffix}")

    # Step 4: Construct the analysis prompt
    # This prompt is carefully designed to get structured, consistent output
    prompt = """Analyze this jewelry product photo in detail.

Return ONLY a JSON object with this exact structure (no additional text):
{
    "product_type": "specific type like 'pendant necklace', 'stud earrings', 'cuff bracelet'",
    "materials": ["list", "of", "materials", "you", "can", "identify"],
    "colors": ["list", "of", "main", "visible", "colors"],
    "style_keywords": ["descriptive", "style", "terms", "like", "boho", "minimalist", "vintage"],
    "estimated_size": "detailed size description based on visual proportions"
}

Guidelines:
- Be specific and detailed in your descriptions
- Focus on features that would help sell the product
- For materials, identify metals (silver, gold, brass) and stones/elements
- For colors, describe actual visible colors, not aspirational ones
- For style keywords, choose 3-5 terms that capture the aesthetic
- For size, estimate based on typical jewelry proportions

Return ONLY the JSON object, no markdown formatting, no explanations."""

    # Step 5: Call Claude vision API
    # HINT: Use anthropic.messages.create() with image content
    #
    # The vision API requires messages with content blocks:
    # - One block for the image (type: "image")
    # - One block for the text prompt (type: "text")
    #
    # message = anthropic_client.messages.create(
    #     model="claude-sonnet-4-20250514",  # Vision-capable model
    #     max_tokens=1024,
    #     messages=[
    #         {
    #             "role": "user",
    #             "content": [
    #                 {
    #                     "type": "image",
    #                     "source": {
    #                         "type": "base64",
    #                         "media_type": media_type,  # "image/jpeg" or "image/png"
    #                         "data": image_data,  # base64 encoded string
    #                     },
    #                 },
    #                 {
    #                     "type": "text",
    #                     "text": prompt
    #                 }
    #             ],
    #         }
    #     ],
    # )

    # Step 6: Extract response text
    # HINT: The response is in message.content[0].text
    # response_text = message.content[0].text.strip()

    # Step 7: Parse JSON response
    # HINT: Use json.loads() to parse the response
    # Handle potential JSON parsing errors
    # try:
    #     product_info = json.loads(response_text)
    # except json.JSONDecodeError as e:
    #     raise ValueError(
    #         f"Claude returned invalid JSON: {response_text[:200]}...\n"
    #         f"JSON error: {e}"
    #     )

    # Step 8: Validate required fields
    # HINT: Check that all expected keys are present
    # required_fields = ['product_type', 'materials', 'colors', 'style_keywords', 'estimated_size']
    # missing_fields = [field for field in required_fields if field not in product_info]
    # if missing_fields:
    #     raise ValueError(f"Missing required fields in response: {missing_fields}")

    # Step 9: Validate field types
    # HINT: Ensure lists are actually lists
    # for field in ['materials', 'colors', 'style_keywords']:
    #     if not isinstance(product_info[field], list):
    #         raise ValueError(f"Expected list for {field}, got {type(product_info[field])}")

    # Step 10: Return validated result
    # return product_info

    # REMOVE THIS LINE when you implement:
    raise NotImplementedError(
        "analyze_image() not yet implemented!\n"
        "Follow the TODO comments and hints above to implement image analysis.\n"
        "\n"
        "Key steps:\n"
        "1. Load image and encode as base64\n"
        "2. Call Claude vision API with image + prompt\n"
        "3. Parse JSON response\n"
        "4. Validate required fields\n"
        "\n"
        "See Claude vision docs: https://docs.anthropic.com/claude/docs/vision"
    )


def validate_product_info(product_info: Dict) -> bool:
    """
    Validate that product_info has all required fields with correct types.

    This is a helper function you can use to check your analyze_image() output.
    PROVIDED complete as a reference for validation patterns.

    Args:
        product_info: Dict returned from analyze_image()

    Returns:
        True if valid, False otherwise

    Example:
        >>> product_info = analyze_image("product.jpg", client)
        >>> if validate_product_info(product_info):
        ...     print("Valid product info!")
    """
    required_fields = {
        'product_type': str,
        'materials': list,
        'colors': list,
        'style_keywords': list,
        'estimated_size': str
    }

    for field, expected_type in required_fields.items():
        if field not in product_info:
            print(f"❌ Missing field: {field}")
            return False

        if not isinstance(product_info[field], expected_type):
            print(f"❌ Wrong type for {field}: expected {expected_type}, got {type(product_info[field])}")
            return False

        # Check lists aren't empty
        if expected_type == list and len(product_info[field]) == 0:
            print(f"⚠️  Warning: {field} is empty")

    return True


# Example usage for testing
if __name__ == "__main__":
    """
    Test the image analyzer.

    Usage:
        python -m src.tools.image_analyzer
    """
    import sys
    import os
    from dotenv import load_dotenv

    load_dotenv()

    print("🔍 Testing Image Analyzer\n")

    # Check for API key
    api_key = os.getenv('ANTHROPIC_API_KEY')
    if not api_key:
        print("❌ ANTHROPIC_API_KEY not set in .env file")
        sys.exit(1)

    client = anthropic.Anthropic(api_key=api_key)

    # Test with sample image
    sample_image = "data/sample_products/silver_pendant.jpg"
    if not Path(sample_image).exists():
        print(f"❌ Sample image not found: {sample_image}")
        print("   Add sample images to data/sample_products/ to test")
        sys.exit(1)

    try:
        print(f"Analyzing: {sample_image}\n")
        result = analyze_image(sample_image, client)

        print("✅ Analysis complete!\n")
        print(json.dumps(result, indent=2))

        print("\n" + "="*60)
        if validate_product_info(result):
            print("✅ Product info validation passed!")
        else:
            print("❌ Product info validation failed")
            sys.exit(1)

    except NotImplementedError as e:
        print(f"📝 {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
