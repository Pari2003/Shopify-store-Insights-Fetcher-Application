from typing import List, Dict
import requests
from bs4 import BeautifulSoup

class ShopifyScraper:
    def __init__(self, website_url: str):
        self.website_url = website_url
        self.soup = None

    def fetch_page(self) -> None:
        try:
            response = requests.get(self.website_url)
            response.raise_for_status()
            self.soup = BeautifulSoup(response.text, 'html.parser')
        except requests.RequestException as e:
            raise Exception(f"Error fetching the page: {e}")

    def get_product_catalog(self) -> List[Dict]:
        products = []
        product_elements = self.soup.select('a[href*="/products/"]')
        for product in product_elements:
            product_name = product.get_text(strip=True)
            product_link = product['href']
            products.append({
                'name': product_name,
                'link': product_link
            })
        return products

    def get_hero_products(self) -> List[Dict]:
        hero_products = []
        hero_elements = self.soup.select('.hero-product a[href*="/products/"]')
        for hero in hero_elements:
            hero_name = hero.get_text(strip=True)
            hero_link = hero['href']
            hero_products.append({
                'name': hero_name,
                'link': hero_link
            })
        return hero_products

    def get_privacy_policy(self) -> str:
        privacy_policy_link = self.soup.find('a', href=lambda href: href and 'privacy' in href)
        return privacy_policy_link['href'] if privacy_policy_link else "Privacy policy not found."

    def get_return_refund_policy(self) -> str:
        return_policy_link = self.soup.find('a', href=lambda href: href and ('return' in href or 'refund' in href))
        return return_policy_link['href'] if return_policy_link else "Return/Refund policy not found."

    def get_faqs(self) -> List[Dict]:
        faqs = []
        faq_elements = self.soup.select('.faq-item')
        for faq in faq_elements:
            question = faq.select_one('.faq-question').get_text(strip=True)
            answer = faq.select_one('.faq-answer').get_text(strip=True)
            faqs.append({
                'question': question,
                'answer': answer
            })
        return faqs

    def get_social_handles(self) -> Dict[str, str]:
        social_links = {}
        social_elements = self.soup.select('a[href*="instagram.com"], a[href*="facebook.com"], a[href*="tiktok.com"]')
        for link in social_elements:
            platform = link['href'].split('.')[1]  # Extract platform name from URL
            social_links[platform] = link['href']
        return social_links

    def get_contact_details(self) -> Dict[str, List[str]]:
        emails = [email.get_text(strip=True) for email in self.soup.select('a[href^="mailto:"]')]
        phones = [phone.get_text(strip=True) for phone in self.soup.select('a[href^="tel:"]')]
        return {
            'emails': emails,
            'phones': phones
        }

    def get_brand_context(self) -> Dict:
        self.fetch_page()
        return {
            'product_catalog': self.get_product_catalog(),
            'hero_products': self.get_hero_products(),
            'privacy_policy': self.get_privacy_policy(),
            'return_refund_policy': self.get_return_refund_policy(),
            'faqs': self.get_faqs(),
            'social_handles': self.get_social_handles(),
            'contact_details': self.get_contact_details(),
        }