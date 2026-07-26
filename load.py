import pandas as pd
from sqlalchemy import text

from database import engine
from logger import logger


def create_tables():
    try:
        logger.info("Creating database tables...")

        with open("sql/create_tables.sql", "r") as file:
            sql_script = file.read()

        with engine.begin() as conn:
            for statement in sql_script.split(";"):
                statement = statement.strip()

                if statement:
                    conn.execute(text(statement))

        logger.info("Database tables created successfully.")

    except Exception as e:
        logger.error(f"Error creating tables: {e}")
        raise


def load_data(customers, products, sales):
    try:
        create_tables()

        logger.info("Loading data into PostgreSQL...")

        with engine.begin() as conn:
            customers.to_sql(
                "customers",
                conn,
                if_exists="append",
                index=False
            )

            products.to_sql(
                "products",
                conn,
                if_exists="append",
                index=False
            )

            sales.to_sql(
                "sales",
                conn,
                if_exists="append",
                index=False
            )

        logger.info("Data loaded successfully.")

    except Exception as e:
        logger.error(f"Loading failed: {e}")
        raise


if __name__ == "__main__":
    customers = pd.read_csv("data/processed/customers.csv")
    products = pd.read_csv("data/processed/products.csv")
    sales = pd.read_csv("data/processed/sales.csv")

    load_data(customers, products, sales)