import requests

#Extract JSON data from API

def api_extractor(api_url):
    json_data = requests.get(api_url).json()

    return json_data
