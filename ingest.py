import requests
from google.cloud import storage

st_obj = storage.Client()

url_to_download = 'https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2025-01.parquet'

response = requests.get(url_to_download)

print(response.status_code)
bucket = st_obj.bucket('data_company_taxi_data')
blob = bucket.blob('yellow_tripdata_2025_01.parquet')
blob.upload_from_string(response.content)