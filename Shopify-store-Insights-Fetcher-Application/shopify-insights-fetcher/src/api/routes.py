from fastapi import APIRouter, HTTPException
from schemas.brand_schema import BrandResponse, BrandInsights
from services.fetcher import fetch_brand_data
from services.persistence import get_brand_by_url
from scrapers.shopify_scraper import ShopifyScraper

router = APIRouter()


@router.get("/fetch-insights", response_model=BrandResponse)
def fetch_insights(website_url: str):
    try:
        brand_data = fetch_brand_data(website_url, save=False)
        if not brand_data:
            raise HTTPException(status_code=401, detail="Website not found")
        insights = BrandInsights(**brand_data)
        return BrandResponse(status="ok", data=insights)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/fetch-and-save", response_model=BrandResponse)
def fetch_and_save(website_url: str):
    try:
        brand_data = fetch_brand_data(website_url, save=True)
        insights = BrandInsights(**brand_data)
        return BrandResponse(status="ok", data=insights)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/saved", response_model=BrandResponse)
def get_saved(website_url: str):
    try:
        data = get_brand_by_url(website_url)
        if not data:
            raise HTTPException(status_code=404, detail="Not found")
        # map DB dict into BrandInsights shape where possible
        insights = BrandInsights(
            product_catalog=data.get("products", []),
            hero_products=[],
            privacy_policy=data.get("privacy_policy", ""),
            return_policy=data.get("return_policy", ""),
            faqs=data.get("faqs", []),
            social_handles=data.get("social_handles", {}),
            contact_details={"emails": [data.get("contact_email")], "phones": [data.get("contact_phone")]},
            brand_context=data.get("about", ""),
            important_links=data.get("important_links", []),
        )
        return BrandResponse(status="ok", data=insights)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/competitors")
def find_competitors(website_url: str, limit: int = 5):
    """Simple competitor finder: scrapes homepage for external Shopify links and returns unique domains."""
    try:
        scraper = ShopifyScraper(website_url)
        scraper.fetch_page()
        links = set()
        for a in scraper.soup.select('a[href]'):
            href = a.get('href')
            if href and 'shopify' in href and href.startswith('http'):
                # extract domain
                try:
                    from urllib.parse import urlparse
                    dom = urlparse(href).netloc
                    if dom and dom != urlparse(website_url).netloc:
                        links.add(dom)
                except Exception:
                    continue
        results = list(links)[:limit]
        return {"competitors": results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))