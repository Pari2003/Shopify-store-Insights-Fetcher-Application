import pytest
from src.services.fetcher import fetch_brand_data

def test_fetch_brand_data_success(mocker):
    mock_url = "https://example-shopify-store.com"
    mock_response = {
        "products": ["Product 1", "Product 2"],
        "hero_products": ["Hero Product 1"],
        "privacy_policy": "Privacy Policy Content",
        "return_policy": "Return Policy Content",
        "faqs": [{"question": "Do you have COD as a payment option?", "answer": "Yes, we do have."}],
        "social_handles": {"instagram": "https://instagram.com/example", "facebook": "https://facebook.com/example"},
        "contact_details": {"email": "contact@example.com", "phone": "+123456789"},
        "about": "About the brand content.",
        "important_links": {"order_tracking": "https://example-shopify-store.com/track", "contact_us": "https://example-shopify-store.com/contact"}
    }

    mocker.patch('src.services.fetcher.fetch_data_from_shopify', return_value=mock_response)
    
    result = fetch_brand_data(mock_url)
    
    assert result == mock_response
    assert "products" in result
    assert "hero_products" in result
    assert "privacy_policy" in result

def test_fetch_brand_data_invalid_url():
    invalid_url = "https://invalid-shopify-store.com"
    
    with pytest.raises(ValueError, match="Website not found"):
        fetch_brand_data(invalid_url)

def test_fetch_brand_data_internal_error(mocker):
    mock_url = "https://example-shopify-store.com"
    mocker.patch('src.services.fetcher.fetch_data_from_shopify', side_effect=Exception("Internal error"))
    
    with pytest.raises(Exception, match="Internal error"):
        fetch_brand_data(mock_url)