import pandas as pd
import requests
from bs4 import BeautifulSoup

# Load links from CSV file
df = pd.read_csv("Saccharomyces boulardii.csv")
links = df['Link'].tolist()  # Extract all links

# Function to fetch and parse product details
def scrape_product_details(link):
    try:
        # Fetch the webpage
        response = requests.get(link)
        if response.status_code != 200:
            print(f"Failed to fetch {link}: {response.status_code}")
            return None

        # Parse the HTML content
        soup = BeautifulSoup(response.text, "html.parser")

        # Dictionary to store details for each product
        product_info = {"Link": link}

        # Extract product details
        product_info["Rating"] = soup.select_one("span#acrPopover").get_text(strip=True) if soup.select_one("span#acrPopover") else "Not available"
        product_info["Reviews"] = soup.select_one("#acrCustomerReviewText").get_text(strip=True) if soup.select_one("#acrCustomerReviewText") else "Not available"
        product_info["Brand Store Link"] = soup.select_one("#bylineInfo")["href"] if soup.select_one("#bylineInfo") else "Not available"
        product_info["Brand Store Name"] = soup.select_one("#bylineInfo").get_text(strip=True) if soup.select_one("#bylineInfo") else "Not available"
        product_info["Brand"] = soup.select_one("tr.po-brand .po-break-word").get_text(strip=True) if soup.select_one("tr.po-brand .po-break-word") else "Not available"
        product_info["Flavour"] = soup.select_one("tr.po-flavor .po-break-word").get_text(strip=True) if soup.select_one("tr.po-flavor .po-break-word") else "Not available"
        product_info["About"] = soup.select_one("ul.a-unordered-list.a-vertical.a-spacing-mini").get_text(strip=True, separator="\n") if soup.select_one("ul.a-unordered-list.a-vertical.a-spacing-mini") else "Not available"
        product_info["Primary Supplement Type"] = soup.select_one("tr.po-primary_supplement_type .po-break-word").get_text(strip=True) if soup.select_one("tr.po-primary_supplement_type .po-break-word") else "Not available"
        product_info["Unit Count"] = soup.select_one("tr.po-unit_count .po-break-word").get_text(strip=True) if soup.select_one("tr.po-unit_count .po-break-word") else "Not available"
        product_info["Item Form"] = soup.select_one("tr.po-item_form .po-break-word").get_text(strip=True) if soup.select_one("tr.po-item_form .po-break-word") else "Not available"
        product_info["Product Benefits"] = soup.select_one("tr.po-product_benefit .po-break-word").get_text(strip=True) if soup.select_one("tr.po-product_benefit .po-break-word") else "Not available"
        product_info["Age Range"] = soup.select_one("tr.po-age_range_description .po-break-word").get_text(strip=True) if soup.select_one("tr.po-age_range_description .po-break-word") else "Not available"
        product_info["Package Info"] = soup.select_one("tr.po-container.type .po-break-word").get_text(strip=True) if soup.select_one("tr.po-container.type .po-break-word") else "Not available"
        product_info["Dosage Form"] = soup.select_one("tr.po-dosage_form .po-break-word").get_text(strip=True) if soup.select_one("tr.po-dosage_form .po-break-word") else "Not available"
        product_info["Special Ingredients"] = soup.select_one("tr.po-special_ingredients .po-break-word").get_text(strip=True) if soup.select_one("tr.po-special_ingredients .po-break-word") else "Not available"
        product_info["Diet Type"] = soup.select_one("tr.po-diet_type .po-break-word").get_text(strip=True) if soup.select_one("tr.po-diet_type .po-break-word") else "Not available"

        return product_info
    except Exception as e:
        print(f"Error while processing {link}: {e}")
        return None

# Iterate over each link and scrape data
all_product_data = []
for link in links:
    print(f"Scraping {link}")
    product_details = scrape_product_details(link)
    if product_details:
        all_product_data.append(product_details)

# Save all product data to a CSV file
df_products = pd.DataFrame(all_product_data)
df_products.to_csv("Detailed_Product_Data.csv", index=False)
