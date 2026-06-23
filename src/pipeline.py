from extract.api_extractor import api_extractor
from transform.transform import transform_data
from load.mysql_loader import load_to_mysql

def main():

    # Extract
    products_data = api_extractor("https://dummyjson.com/products")
    print("Extracting JSON file from API Server was completed!")

    # Transform
    products_df = transform_data(products_data)
    print("Transforming data was completed!")

    # Load
    load_to_mysql(products_df)
    print("Loading data to MySQL Database was completed!")

    print("The JSON-API-ETL Pipeline was successfully completed!")

if __name__ == "__main__":
    main()