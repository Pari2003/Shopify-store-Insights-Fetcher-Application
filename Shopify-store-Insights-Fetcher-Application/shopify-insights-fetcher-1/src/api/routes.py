from fastapi import APIRouter, HTTPException
from schemas.brand_schema import BrandData
from services.fetcher import fetch_brand_data

router = APIRouter()

@router.get("/fetch-insights", response_model=BrandData)
async def fetch_insights(website_url: str):
    try:
        brand_data = await fetch_brand_data(website_url)
        if not brand_data:
            raise HTTPException(status_code=401, detail="Website not found")
        return brand_data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))