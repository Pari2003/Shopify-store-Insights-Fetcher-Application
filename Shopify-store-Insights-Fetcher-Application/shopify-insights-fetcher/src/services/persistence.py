from typing import Dict, Any, Optional
import json
from db.database import SessionLocal, engine
from models.db_models import Base, Brand, Product

# Ensure tables exist (safe to call on startup)
Base.metadata.create_all(bind=engine)


def save_brand_insights(insights: Dict[str, Any]) -> int:
    """Save brand insights dict into DB. Returns the brand id."""
    db = SessionLocal()
    try:
        website = insights.get("website_url") or insights.get("brand_url")
        name = insights.get("brand_name") or website
        brand = Brand(
            name=name,
            website_url=website,
            about=insights.get("brand_context") or "",
            contact_email=insights.get("contact_details", {}).get("emails", [None])[0],
            contact_phone=insights.get("contact_details", {}).get("phones", [None])[0],
            social_handles=json.dumps(insights.get("social_handles", {})),
            privacy_policy=insights.get("privacy_policy", ""),
            return_policy=insights.get("return_policy", ""),
            faqs=json.dumps(insights.get("faqs", [])),
            important_links=json.dumps(insights.get("important_links", [])),
        )
        db.add(brand)
        db.commit()
        db.refresh(brand)

        # Save products
        products = insights.get("product_catalog", [])
        for p in products:
            prod = Product(
                brand_id=brand.id,
                name=p.get("title") or p.get("name") or "",
                description=p.get("description") or p.get("raw", {}).get("body_html" , ""),
                price=str(p.get("price") or ""),
                image_url=p.get("image_url") or p.get("raw", {}).get("images", [{}])[0].get("src"),
                product_url=p.get("link") or p.get("raw", {}).get("handle")
            )
            db.add(prod)
        db.commit()
        return brand.id
    finally:
        db.close()


def get_brand_by_url(website_url: str) -> Optional[Dict[str, Any]]:
    db = SessionLocal()
    try:
        brand = db.query(Brand).filter(Brand.website_url == website_url).first()
        if not brand:
            return None
        products = db.query(Product).filter(Product.brand_id == brand.id).all()
        return {
            "id": brand.id,
            "name": brand.name,
            "website_url": brand.website_url,
            "about": brand.about,
            "contact_email": brand.contact_email,
            "contact_phone": brand.contact_phone,
            "social_handles": json.loads(brand.social_handles or "{}"),
            "privacy_policy": brand.privacy_policy,
            "return_policy": brand.return_policy,
            "faqs": json.loads(brand.faqs or "[]"),
            "important_links": json.loads(brand.important_links or "[]"),
            "products": [
                {
                    "id": p.id,
                    "name": p.name,
                    "description": p.description,
                    "price": p.price,
                    "image_url": p.image_url,
                    "product_url": p.product_url,
                }
                for p in products
            ]
        }
    finally:
        db.close()
