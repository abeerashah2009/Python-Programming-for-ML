# Lab 35: Basic Web Scraping for ML Data

## Objectives
- Understand basic web scraping.
- Fetch webpages using Requests.
- Parse HTML using BeautifulSoup.
- Extract and clean product data.
- Export structured data into CSV for ML applications.

## Environment
- Ubuntu 24.04
- Python 3.12.3
- Requests 2.32.3
- BeautifulSoup4 4.12.3
- Pandas

## Tasks Completed

### Task 1: Install Libraries
- Installed Requests, BeautifulSoup4, and Pandas.
- Verified successful library imports.
- Configured the system CA certificate bundle for HTTPS requests.

### Task 2: Fetch and Parse Webpages
- Fetched https://example.com successfully.
- Created a local HTML product catalog.
- Started a local HTTP server.
- Retrieved webpage content using Requests.
- Parsed HTML using BeautifulSoup.

### Task 3: Extract and Clean Data
- Extracted webpage title and H1 heading.
- Extracted three product records.
- Removed currency symbols and whitespace.
- Converted price and rating into numeric values.
- Exported cleaned data to `data.csv`.

## Results
- Both webpage requests returned HTTP 200.
- Three products extracted successfully.
- CSV file generated successfully.
- Data validation assertions passed.
- Python compilation passed.

## Files
- `products.html` — Sample product webpage.
- `scrape.py` — Web scraping and cleaning script.
- `data.csv` — Cleaned product dataset.
- `requirements.txt` — Python dependencies.
- `evidence/scraping_output.txt` — Execution evidence.
- `evidence/environment.txt` — Environment details.
- `.gitignore` — Excludes unnecessary files.

## Execution
```bash
python3 scrape.py
```

## Final Result
**ALL WEB SCRAPING TASKS PASSED**
