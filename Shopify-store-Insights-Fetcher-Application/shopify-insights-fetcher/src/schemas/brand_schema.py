from pydantic import BaseModel
from typing import List, Optional, Dict, Any



class Product(BaseModel):
    id: Optional[int] = None
    title: Optional[str] = None
    price: Optional[float] = None
    description: Optional[str] = None
    image_url: Optional[str] = None
    # raw field to carry original product dict if needed
    raw: Optional[Dict[str, Any]] = None


class BrandInsights(BaseModel):
    product_catalog: List[Product] = []
    hero_products: List[Product] = []
    privacy_policy: Optional[str] = ""
    return_policy: Optional[str] = ""
    faqs: List[Dict[str, Any]] = []
    social_handles: Dict[str, str] = {}
    contact_details: Dict[str, Any] = {}
    brand_context: Optional[str] = ""
    important_links: List[str] = []


class BrandResponse(BaseModel):
    status: str
    data: Optional[BrandInsights] = None
    error: Optional[str] = None