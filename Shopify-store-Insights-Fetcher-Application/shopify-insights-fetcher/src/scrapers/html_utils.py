def extract_text_from_html(html_content):
    from bs4 import BeautifulSoup

    soup = BeautifulSoup(html_content, 'html.parser')
    return soup.get_text()

def extract_links_from_html(html_content):
    from bs4 import BeautifulSoup

    soup = BeautifulSoup(html_content, 'html.parser')
    return [a['href'] for a in soup.find_all('a', href=True)]

def extract_meta_description(html_content):
    from bs4 import BeautifulSoup

    soup = BeautifulSoup(html_content, 'html.parser')
    meta_description = soup.find('meta', attrs={'name': 'description'})
    return meta_description['content'] if meta_description else None

def extract_faqs(html_content):
    from bs4 import BeautifulSoup

    soup = BeautifulSoup(html_content, 'html.parser')
    faqs = []
    faq_elements = soup.find_all(class_='faq')  # Adjust class name based on actual HTML structure
    for faq in faq_elements:
        question = faq.find(class_='question').get_text(strip=True)
        answer = faq.find(class_='answer').get_text(strip=True)
        faqs.append({'question': question, 'answer': answer})
    return faqs