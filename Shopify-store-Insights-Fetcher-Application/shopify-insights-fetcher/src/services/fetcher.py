from typing import Any, Dict
import requests
from fastapi import HTTPException
from scrapers.shopify_scraper import ShopifyScraper
from services.persistence import save_brand_insights


def fetch_brand_data(website_url: str, save: bool = False) -> Dict[str, Any]:
    """
    Fetch brand data using the Shopify JSON endpoint and homepage scraping.
    Returns a dict matching the BrandInsights model shape.
    """
    try:
        # Attempt to fetch /products.json to get a canonical product catalog
        products = []
        try:
            r = requests.get(f"{website_url.rstrip('/')}/products.json", timeout=10)
            r.raise_for_status()
            products = r.json().get("products", [])
        except requests.RequestException:
            # Not all stores expose products.json or it might be blocked; we'll fallback to scraper
            products = []

        scraper = ShopifyScraper(website_url)
        scraper.fetch_page()

        hero_products = scraper.get_hero_products()
        privacy_policy = scraper.get_privacy_policy()
        return_policy = scraper.get_return_refund_policy()
        faqs = scraper.get_faqs()
        social_handles = scraper.get_social_handles()
        contact_details = scraper.get_contact_details()
        brand_context = ""  # could aggregate textual content if needed
        important_links = []

        # Normalize products into a simple list of dicts
        normalized_products = []
        for p in products:
            # products from products.json have different shapes; keep minimal fields
            normalized_products.append({
                "id": p.get("id"),
                "title": p.get("title"),
                "description": p.get("body_html"),
                "price": (p.get("variants") or [{}])[0].get("price"),
                "image_url": (p.get("images") or [{}])[0].get("src"),
                "raw": p,
            })

        # If products.json returned empty, fall back to scraper product links
        if not normalized_products:
            for p in scraper.get_product_catalog():
                normalized_products.append({
                    "title": p.get("name"),
                    "link": p.get("link"),
                    "raw": p,
                })

        result = {
            "product_catalog": normalized_products,
            "hero_products": hero_products,
            "privacy_policy": privacy_policy,
            "return_policy": return_policy,
            "faqs": faqs,
            "social_handles": social_handles,
            "contact_details": contact_details,
            "brand_context": brand_context,
            "important_links": important_links,
        }

        # annotate with source url for persistence
        result["website_url"] = website_url

        # If we couldn't extract any meaningful insights, treat as "website not found"
        has_insight = bool(
            normalized_products
            or hero_products
            or (privacy_policy and privacy_policy.strip())
            or (faqs and len(faqs) > 0)
            or (social_handles and len(social_handles) > 0)
            or (contact_details and (contact_details.get('emails') or contact_details.get('phones')))
            or (brand_context and brand_context.strip())
            or (important_links and len(important_links) > 0)
        )

        if not has_insight:
            # No useful data found — surface as 401 (per requirement)
            raise HTTPException(status_code=401, detail="Website not found or no visible data")

        if save:
            try:
                save_brand_insights(result)
            except Exception:
                # don't let persistence failures hide the fetched result
                pass

        return result

    except requests.HTTPError as http_err:
        raise HTTPException(status_code=401, detail=f"Website not found: {http_err}")
    except Exception as err:
        raise HTTPException(status_code=500, detail=f"Internal error occurred: {err}")