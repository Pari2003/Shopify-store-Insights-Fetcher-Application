# Shopify Insights Fetcher

## Overview
The Shopify Insights Fetcher is a Python application designed to scrape and fetch insights from Shopify e-commerce websites. It provides a structured API to retrieve various data points about a brand's online store without using the official Shopify API.

## Features
- Fetches the entire product catalog of a Shopify store.
- Retrieves hero products displayed on the homepage.
- Gathers privacy policy and return/refund policies.
- Extracts frequently asked questions (FAQs) and their answers.
- Collects social media handles and contact details.
- Provides brand context and important links.

## Technologies Used
- Python
- FastAPI
- Pydantic
- MySQL (for data persistence)
- Web scraping libraries (e.g., BeautifulSoup, requests)

## Project Structure
```
shopify-insights-fetcher
├── src
│   ├── main.py               # Entry point of the application
│   ├── api                   # API routes and dependencies
│   ├── services              # Business logic for fetching and parsing data
│   ├── scrapers              # Web scraping logic
│   ├── schemas               # Pydantic models for data validation
│   ├── models                # Database models
│   ├── db                    # Database connection and operations
│   ├── config                # Configuration settings
│   └── tests                 # Unit tests for the application
├── requirements.txt          # Project dependencies
├── Dockerfile                # Docker image instructions
├── .gitignore                # Files to ignore in Git
├── uvicorn.sh               # Script to run the FastAPI application
└── README.md                 # Project documentation
```

## Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   cd shopify-insights-fetcher
   ```

2. Create a virtual environment (optional but recommended):
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Running the Application
To run the FastAPI application, use the provided shell script:
```
bash uvicorn.sh
```
Alternatively, you can run it directly with Uvicorn:
```
uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
```

## Quickstart (Windows PowerShell)

1) From the `shopify-insights-fetcher` folder run the helper script:

   Set-Location "."
   .\run.ps1

2) The script will create a `.venv`, install dependencies from `requirements.txt`, copy `src/.env.example` to `src/.env` (if missing) and start Uvicorn.

3) Edit `src/.env` and set `DATABASE_URL` and `API_KEY` as needed. For a fast local run, you can use:

   DATABASE_URL=sqlite:///./test.db
   API_KEY=changeme

4) Open http://localhost:8000/ to verify the server is running.

## API Usage
The application exposes an API endpoint to fetch brand insights. You can test the API using tools like Postman or curl.

### Example Request
```
GET /api/brand-insights?website_url=<shopify-store-url>
```

### Example Response
```json
{
  "success": true,
  "data": {
    "product_catalog": [...],
    "hero_products": [...],
    "privacy_policy": "...",
    "return_policy": "...",
    "faqs": [...],
    "social_handles": {...},
    "contact_details": {...},
    "brand_context": "...",
    "important_links": {...}
  }
}
```

## Contributing
Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for details.
