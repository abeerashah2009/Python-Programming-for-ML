import requests
import pandas as pd
from bs4 import BeautifulSoup

# Task 2: Fetch webpages
for url in ["https://example.com", "http://localhost:8000/products.html"]:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    print(url, "->", response.status_code, len(response.content), "bytes")

# Task 3: Parse HTML
response = requests.get("http://localhost:8000/products.html", timeout=10)
response.raise_for_status()
soup = BeautifulSoup(response.content, "html.parser")

print("Title:", soup.title.get_text().strip())
print("H1:", repr(soup.h1.get_text()))

# Extract and clean product data
rows = [
    [td.get_text(strip=True) for td in tr.find_all("td")]
    for tr in soup.select("#products tr")[1:]
]

df = pd.DataFrame(rows, columns=["name", "price", "rating"])
df["price"] = df["price"].str.replace("$", "", regex=False).astype(float)
df["rating"] = df["rating"].astype(float)

assert len(df) == 3
assert df["price"].notna().all()
assert df["rating"].notna().all()

df.to_csv("data.csv", index=False)

print("\nCleaned Product Data:")
print(df)
print("\nCSV saved successfully!")
print("ALL WEB SCRAPING TASKS PASSED")
