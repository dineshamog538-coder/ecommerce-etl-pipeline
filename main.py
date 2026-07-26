from extract import extract_data
from transform import transform_data
from load import load_data
from logger import logger

def main():
    logger.info("ETL Pipeline Started")

    customers, products, sales = extract_data()

    if customers is None:
        logger.error("Extraction failed.")
        return

    customers, products, sales = transform_data(customers, products, sales)

    if customers is None:
        logger.error("Transformation failed.")
        return

    load_data(customers, products, sales)

    logger.info("ETL Pipeline Completed Successfully")

if __name__ == "__main__":
    main()