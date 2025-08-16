from pydantic import BaseModel
from typing import List, Optional

class Product(BaseModel):
    id: int
    title: str
    price: float
    description: str
    image_url: str

class BrandInsights(BaseModel):
    product_catalog: List[Product]
    hero_products: List[Product]
    privacy_policy: str
    return_policy: str
    faqs: List[dict]
    social_handles: dict
    contact_details: dict
    brand_context: str
    important_links: dict

class BrandRequest(BaseModel):
    website_url: str

class BrandResponse(BaseModel):
    status: str
    data: Optional[BrandInsights] = None
    error: Optional[str] = None