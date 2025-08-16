import sys
import pathlib
import pytest

# Ensure src is on path
HERE = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))

from services.fetcher import fetch_brand_data


def test_live_fetch_real_shopify_site():
    """Live smoke test: fetch a real Shopify store and assert minimal shape."""
    url = "https://memy.co.in"
    data = fetch_brand_data(url, save=False)
    assert isinstance(data, dict), "Expected a dict result"
    # minimal expected keys
    for k in ("product_catalog", "hero_products", "privacy_policy"):
        assert k in data, f"Missing key {k} in result"
    # product_catalog should be a list
    assert isinstance(data.get("product_catalog"), list), "product_catalog must be a list"
    # hero_products should be a list
    assert isinstance(data.get("hero_products"), list), "hero_products must be a list"

if __name__ == '__main__':
    pytest.main([str(__file__)])
