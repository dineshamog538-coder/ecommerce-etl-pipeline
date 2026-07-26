import pandas as pd
from logger import logger

def extract_data():
    try:
        logger.info("Reading CSV files...")

        customers = pd.read_csv("data/raw/customers.csv")
        products = pd.read_csv("data/raw/products.csv")
        sales = pd.read_csv("data/raw/sales.csv")

        logger.info("CSV files loaded successfully.")

        return customers, products, sales

    except Exception as e:
        logger.error(f"Error while reading CSV files: {e}")
        print(e)
        return None, None, None


if __name__ == "__main__":
    customers, products, sales = extract_data()