import pandas as pd
from logger import logger

def transform_data(customers, products, sales):
    try:
        logger.info("Transformation started.")

        # Remove duplicates
        customers = customers.drop_duplicates()
        products = products.drop_duplicates()
        sales = sales.drop_duplicates()

        # Merge tables
        sales = sales.merge(products, on="product_id", how="left")

        # Create total_amount
        sales["total_amount"] = sales["quantity"] * sales["price"]

        # Save processed files
        customers.to_csv("data/processed/customers.csv", index=False)
        products.to_csv("data/processed/products.csv", index=False)
        sales.to_csv("data/processed/sales.csv", index=False)

        logger.info("Transformation completed successfully.")

        return customers, products, sales

    except Exception as e:
        logger.error(f"Transformation failed: {e}")
        print(e)
        return None, None, None