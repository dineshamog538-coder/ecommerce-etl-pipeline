# 🛒 E-Commerce ETL Pipeline

## 📖 Overview

The E-Commerce ETL Pipeline is a Python-based data engineering project that demonstrates the complete ETL (Extract, Transform, Load) process using Python, Pandas, SQLAlchemy, and PostgreSQL.

The pipeline extracts raw CSV files, transforms the data by cleaning, merging, and calculating business metrics, and loads the processed data into a PostgreSQL database.

This project follows industry-standard software engineering practices including modular code organization, logging, exception handling, environment variable configuration, and relational database design.

---

## 🎯 Objectives

- Build a complete ETL pipeline using Python.
- Perform data extraction from CSV files.
- Clean and transform data using Pandas.
- Load processed data into PostgreSQL.
- Implement logging and exception handling.
- Use SQL schema with primary and foreign keys.
- Follow an industry-style project structure.


## 🛠️ Tech Stack

**Backend**
- Python

**Data Processing**
- Pandas

**Database**
- PostgreSQL

**ORM**
- SQLAlchemy

**Database Driver**
- Psycopg2

**Configuration**
- Python Dotenv

**Tools**
- Git
- GitHub

---

## 📂 Project Structure

```text
ecommerce-etl-pipeline/
│
├── data/
│   ├── raw/                  # Input CSV files
│   └── processed/            # Transformed CSV files
│
├── logs/                     # Log files generated during execution
│
├── sql/
│   └── create_tables.sql     # Database schema
│
├── .env                      # Environment variables
├── .gitignore                # Git ignore rules
├── config.py                 # Database configuration
├── database.py               # SQLAlchemy database engine
├── extract.py                # Extract stage
├── transform.py              # Transform stage
├── load.py                   # Load stage
├── logger.py                 # Logging configuration
├── main.py                   # Pipeline entry point
├── requirements.txt          # Project dependencies
└── README.md                 # Project documentation
```

---

## 🔄 ETL Workflow

```text
                Raw CSV Files
                      │
                      ▼
               📥 Extract Data
                      │
                      ▼
          🔄 Transform & Clean Data
                      │
                      ▼
          💾 Save Processed CSV Files
                      │
                      ▼
        🗄️ Create Database Tables
                      │
                      ▼
         📤 Load Data into PostgreSQL
                      │
                      ▼
              ✅ ETL Pipeline Complete
```

---

## ✨ Features

- 📥 Extracts data from multiple CSV files.
- 🧹 Cleans and transforms raw data using Pandas.
- 🔗 Merges datasets to create enriched records.
- 📊 Calculates business metrics such as `total_amount`.
- 💾 Saves transformed data into processed CSV files.
- 🗄️ Creates database tables using SQL schema.
- 📤 Loads data into PostgreSQL using SQLAlchemy.
- 📝 Generates execution logs for monitoring and debugging.
- ⚠️ Implements exception handling for robust execution.
- 🔒 Stores database credentials securely using environment variables (`.env`).
- 🔄 Uses transaction-based loading to ensure data consistency.

---

## 🚀 Getting Started

### Prerequisites

Before running the project, make sure you have the following installed:

- Python 3.10 or later
- PostgreSQL
- Git

### Installation

1. Clone the repository

```bash
git clone https://github.com/your-username/ecommerce-etl-pipeline.git
```

2. Navigate to the project directory

```bash
cd ecommerce-etl-pipeline
```

3. Install the required dependencies

```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project root and add your PostgreSQL credentials

```env
DB_USER=your_username
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=ecommerce_db
```

5. Make sure PostgreSQL is running and create the database.

### Run the Project

Execute the following command:

```bash
python main.py
```

After successful execution:

- Processed CSV files will be generated inside `data/processed/`
- Tables will be created in PostgreSQL
- Data will be loaded into the database
- Execution logs will be stored in the `logs/` folder