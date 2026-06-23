import pandas as pd
import json

# Transform JSON data to pandas DataFrame

def transform_data(data):

    # Transform data to DataFrame
    df = pd.DataFrame(data['products'])

    # Normalise the columns with nested json
    df = pd.json_normalize(data["products"])

    # Renaming the flattened columns
    df.columns = (
        df.columns
        .str.replace(".", "_", regex=False)
        .str.lower()
    )

    # Store columns with lists data into json
    df["tags"] = df["tags"].apply(json.dumps)
    df["images"] = df["images"].apply(json.dumps)
    df["reviews"] = df["reviews"].apply(json.dumps)

    # Cleaning the datetime by removing the time zone
    def clean_datetime_column(series):
        return (
        pd.to_datetime(series, errors="coerce")
          .dt.tz_localize(None)
            )
    df["meta_updatedat"] = clean_datetime_column(df["meta_updatedat"])
    df["meta_createdat"] = clean_datetime_column(df["meta_createdat"])

    return df