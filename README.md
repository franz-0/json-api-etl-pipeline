# JSON API ETL Pipeline with Python, Pandas, and MySQL

## Project Overview

This project demonstrates an end-to-end ETL (Extract, Transform, Load) pipeline that retrieves product data from the DummyJSON API, transforms nested JSON structures into a relational format, and loads the cleaned data into a MySQL database for analysis.

The goal of this project is to practice real-world data engineering concepts such as API integration, JSON normalization, data transformation, relational data modeling, and database loading using Python and SQL.

---

## Objectives

- Extract product data from a REST API
- Parse and normalize nested JSON objects
- Transform and clean data using Pandas
- Convert nested arrays into relational tables
- Load cleaned data into MySQL
- Build a reproducible ETL workflow
- Practice data warehouse modeling concepts

---

## Data Source

API Provider: DummyJSON

Endpoint:

https://dummyjson.com/products

Sample Data Includes:

- Product Information
- Categories
- Pricing
- Inventory
- Product Dimensions
- Product Images
- Product Tags
- Customer Reviews
- Product Metadata

---

## Architecture

```text
API Source
    │
    ▼
Extract
    │
    ▼
Raw JSON
    │
    ▼
Transform
    │
    ├── Flatten Nested Objects
    ├── Clean Datatypes
    ├── Handle Missing Values
    ├── Normalize Arrays
    │
    ▼
Load
    │
    ▼
MySQL Database
```

---

## Project Structure

```text
json-api-etl/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── logs/
│
├── sql/
│   ├── schema.sql
│   └── analysis_queries.sql
│
├── src/
│   ├── extract/
│   │   └── api_extractor.py
│   │
│   ├── transform/
│   │   └── transformer.py
│   │
│   ├── load/
│   │   └── mysql_loader.py
│   │
│   ├── utils/
│   └── pipeline.py
│
├── tests/
│
├── .env
├── requirements.txt
├── pyproject.toml
└── README.md
```

---

## Technologies Used

- Python
- Pandas
- Requests
- MySQL
- SQLAlchemy
- JSON
- Git
- GitHub

---

## ETL Process

### Extract

Retrieve product data from the DummyJSON API.

Tasks:

- Connect to API endpoint
- Retrieve JSON response
- Store raw JSON locally
- Log extraction results

---

### Transform

Clean and normalize nested JSON structures.

Examples:

#### Flatten Nested Dictionaries

Before:

```json
{
  "dimensions": {
    "width": 23.17,
    "height": 14.43,
    "depth": 28.01
  }
}
```

After:

```text
dimensions_width
dimensions_height
dimensions_depth
```

#### Normalize Arrays

Tags:

```json
["beauty", "cosmetics"]
```

Becomes:

```text
product_id | tag
-----------+-----------
1          | beauty
1          | cosmetics
```

Reviews:

```json
[
  {
    "rating": 5,
    "comment": "Excellent"
  }
]
```

Becomes:

```text
product_id | rating | comment
-----------+--------+---------
1          | 5      | Excellent
```

---

### Load

Load transformed data into MySQL tables.

Tables:

#### dim_products

Stores core product information.

#### product_tags

Stores product tags.

#### product_images

Stores product image URLs.

#### product_reviews

Stores customer reviews.

---

## Database Model

```text
dim_products
    │
    ├── product_tags
    │
    ├── product_images
    │
    └── product_reviews
```

Relationships:

- One Product → Many Tags
- One Product → Many Images
- One Product → Many Reviews

---

## Data Quality Checks

Implemented checks include:

- Null value detection
- Datatype validation
- Duplicate record detection
- Datetime conversion validation
- Row count verification

---

## Example Analytics

Possible SQL analyses:

- Products by category
- Average product rating
- Inventory distribution
- Top reviewed products
- Products with highest discounts
- Review sentiment analysis
- Product count per brand

---

## Learning Outcomes

Through this project I practiced:

- API consumption using Python
- JSON parsing and normalization
- Data cleaning with Pandas
- Relational database design
- ETL pipeline development
- MySQL data loading
- SQL analysis
- Git version control

---

## Future Improvements

Planned enhancements:

- Incremental loading
- Docker containerization
- Automated scheduling
- Data validation framework
- Logging and monitoring
- Unit testing
- Data warehouse star schema
- Dashboard visualization using Power BI

---

## Author : Francis Benitez

Created as part of my Data Engineering learning journey to strengthen skills in Python, SQL, ETL development, and database design.
