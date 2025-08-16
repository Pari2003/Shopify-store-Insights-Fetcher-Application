from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Brand(Base):
    __tablename__ = 'brands'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    website_url = Column(String(255), unique=True, nullable=False)
    about = Column(Text, nullable=True)
    contact_email = Column(String(255), nullable=True)
    contact_phone = Column(String(50), nullable=True)
    social_handles = Column(Text, nullable=True)  # JSON string for social media links
    privacy_policy = Column(Text, nullable=True)
    return_policy = Column(Text, nullable=True)
    faqs = Column(Text, nullable=True)  # JSON string for FAQs
    important_links = Column(Text, nullable=True)  # JSON string for important links

class Product(Base):
    __tablename__ = 'products'

    id = Column(Integer, primary_key=True, index=True)
    brand_id = Column(Integer, nullable=False)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    price = Column(String(50), nullable=False)
    image_url = Column(String(255), nullable=True)
    product_url = Column(String(255), nullable=True)