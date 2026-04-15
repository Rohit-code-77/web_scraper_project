# Amazon Product Web Scraper

This project is a Python-based web scraper designed to extract detailed product information from Amazon product pages. It reads a list of product URLs from an input CSV file, scrapes specific details, and saves the consolidated data into a new CSV file.

## Features

*   **Data Extraction**: Extracts various product details including:
    *   Rating and Reviews
    *   Brand Information (Name, Store Link)
    *   Product Specifics (Flavour, Unit Count, Item Form, etc.)
    *   "About this item" description
    *   Supplement details (Primary Supplement Type, Special Ingredients, etc.)
*   **Error Handling**: Gracefully handles connection errors or missing data fields for individual products.
*   **CSV Export**: Compiles all scraped data into a structured CSV file.

## Prerequisites

*   Python 3.x
*   Required Python libraries:
    *   `pandas`
    *   `requests`
    *   `beautifulsoup4`

## Installation

Install the required dependencies using pip:

```bash
pip install pandas requests beautifulsoup4
```

## Usage

1.  **Prepare Input Data**:
    Ensure you have an input CSV file named `Saccharomyces boulardii.csv` in the same directory. This file must contain a column named `Link` which holds the URLs of the Amazon products you wish to scrape.

2.  **Run the Scraper**:
    Execute the Python script:

    ```bash
    python scraper.py
    ```

3.  **View Results**:
    Once the script finishes running, the scraped data will be saved to a new file named `Detailed_Product_Data.csv` in the project directory.