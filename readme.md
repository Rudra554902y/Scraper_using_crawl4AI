# 🧪 Trace Minerals Product Scraper

A Python-based web scraper for extracting structured product data from the Trace Minerals website using the Shopify JSON API. This tool gathers information such as product name, price, description, categories, and product URLs, and saves it in a structured JSON file for downstream processing or analysis.

---

## 🚀 Features

- ✅ No browser automation required — fast and lightweight
- ✅ Extracts complete product data from Shopify backend API
- ✅ Saves output in a clean JSON format
- ✅ Easy to configure and extend
- ✅ Minimal dependencies

---

## 📦 Extracted Data

Each product object in the output JSON includes:

- Product Title
- Price (in USD)
- Description (HTML)
- Categories/Tags
- Product URL

Example:
```json
{
  "title": "ConcenTrace® Trace Mineral Drops",
  "price": "29.99",
  "description": "<p>Trace Mineral Drops is a concentrated mineral supplement...</p>",
  "tags": ["Minerals", "Electrolytes"],
  "product_url": "https://www.traceminerals.com/products/concentrace-trace-mineral-drops"
}
```

---

## 🔧 Project Structure

```bash
trace_minerals_scraper/
├── run_scraper.py                    # Main script to execute scraper
├── output/
│   └── trace_minerals_products.json  # Output file
├── README.md                         # Project documentation
└── requirements.txt                  # Python dependencies (optional)
```

---

## 📚 Requirements

- Python 3.7+
- requests

Install dependencies:

```bash
pip install requests
```

---

## 🏃‍♀️ Usage

1. Clone the repository or copy the files.

2. Run the scraper:

```bash
python run_scraper.py
```

3. The output file will be saved at:

```
output/trace_minerals_products.json
```

---

## 💡 How It Works

This scraper utilizes the Shopify Storefront API to directly fetch product metadata from:

```
https://www.traceminerals.com/products.json
```

This method is highly efficient and avoids the need for crawling or dynamic browser rendering.

---

## 🧩 TODO

- [ ] Add CSV export
- [ ] Add support for product images
- [ ] Integrate with a database (e.g., MongoDB or SQLite)

---

## 📄 License

This project is open-source and available under the MIT License.
