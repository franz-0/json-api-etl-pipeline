json_api_etl/
│
├── data/
│ ├── raw/
│ │ └── api_response.json
│ │
│ ├── processed/
│ │ └── transformed_data.csv
│ │
│ └── archive/
│
├── logs/
│ └── pipeline.log
│
├── sql/
│ ├── schema.sql
│ ├── staging_tables.sql
│ └── procedures.sql
│
├── src/
│ │
│ ├── extract/
│ │ └── api_extractor.py
│ │
│ ├── transform/
│ │ └── transformer.py
│ │
│ ├── load/
│ │ └── mysql_loader.py
│ │
│ ├── config/
│ │ └── settings.py
│ │
│ ├── utils/
│ │ ├── logger.py
│ │ └── database.py
│ │
│ └── pipeline.py
│
├── tests/
│ ├── test_extract.py
│ ├── test_transform.py
│ └── test_load.py
│
├── .env
├── .gitignore
├── pyproject.toml
├── README.md
└── requirements.txt
