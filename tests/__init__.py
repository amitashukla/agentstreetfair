"""
Tests for Agent Street Fair - Listing Agent Luna

Test organization:
- test_image_analyzer.py: Unit tests for image analysis
- test_price_researcher.py: Unit tests for pricing research
- test_shopify_creator.py: Integration tests for Shopify API
- test_end_to_end.py: Full pipeline tests

Running tests:
    # Run all tests
    pytest tests/ -v

    # Run specific test file
    pytest tests/test_image_analyzer.py -v

    # Run only fast tests (skip integration tests)
    pytest tests/ -v -m "not integration and not slow"

    # Run with coverage
    pytest tests/ -v --cov=src

Markers:
    @pytest.mark.integration - Tests that make real API calls
    @pytest.mark.slow - Tests that take >10 seconds
"""
