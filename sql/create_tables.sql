DROP TABLE IF EXISTS sales;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS customers;

CREATE TABLE customers (
    customer_id VARCHAR(10) PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    city VARCHAR(50),
    state VARCHAR(50)
);

CREATE TABLE products (
    product_id VARCHAR(10) PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL,
    category VARCHAR(50),
    price DECIMAL(10,2) NOT NULL CHECK (price >= 0)
);

CREATE TABLE sales (
    order_id VARCHAR(10) PRIMARY KEY,

    customer_id VARCHAR(10) NOT NULL,

    product_id VARCHAR(10) NOT NULL,

    quantity INT NOT NULL CHECK (quantity > 0),

    order_date DATE,

    product_name VARCHAR(100),

    category VARCHAR(50),

    price DECIMAL(10,2),

    total_amount DECIMAL(10,2),

    CONSTRAINT fk_customer
        FOREIGN KEY(customer_id)
        REFERENCES customers(customer_id),

    CONSTRAINT fk_product
        FOREIGN KEY(product_id)
        REFERENCES products(product_id)
);