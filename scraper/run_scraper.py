import requests
import json
import os

# Define the output file path
output_dir = os.path.join(os.getcwd(), "output")
os.makedirs(output_dir, exist_ok=True)
output_file = os.path.join(output_dir, "trace_minerals_products.json")

# Define the JSON endpoint URL
json_url = "https://www.traceminerals.com/collections/all/products.json"

try:
    # Send a GET request to the JSON endpoint
    response = requests.get(json_url)
    response.raise_for_status()  # Raise an exception for HTTP errors

    # Parse the JSON response
    products_data = response.json().get("products", [])

    # Extract relevant product information
    extracted_products = []
    for product in products_data:
        product_info = {
            "title": product.get("title"),
            "handle": product.get("handle"),
            "product_url": f"https://www.traceminerals.com/products/{product.get('handle')}",
            "description": product.get("body_html"),
            "product_type": product.get("product_type"),
            "vendor": product.get("vendor"),
            "variants": [
                {
                    "title": variant.get("title"),
                    "price": variant.get("price"),
                    "sku": variant.get("sku")
                }
                for variant in product.get("variants", [])
            ],
            "images": product.get("images", [])
        }
        extracted_products.append(product_info)

    # Save the extracted data to a JSON file
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(extracted_products, f, indent=2)

    print(f"Successfully extracted {len(extracted_products)} products to {output_file}")

except requests.exceptions.RequestException as e:
    print(f"An error occurred while fetching data: {e}")
