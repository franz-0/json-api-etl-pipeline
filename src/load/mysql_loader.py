import os
from sqlalchemy import create_engine
from dotenv import load_dotenv

# Load the data to MySQL database

# Load environment variables from .env file
load_dotenv()

# MySQL connection details
DB_HOST=os.getenv("DB_HOST")
DB_PORT=os.getenv("DB_PORT")
DB_NAME=os.getenv("DB_NAME")
DB_USER=os.getenv("DB_USER")
DB_PASSWORD=os.getenv("DB_PASSWORD")

def load_to_mysql(products_df):
    DATABASE_CONNECTION = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    engine = create_engine(DATABASE_CONNECTION)

    products_df.to_sql(
        name="stg_products", #Create a table
        con=engine,
        if_exists="replace",
        index = False
    )
