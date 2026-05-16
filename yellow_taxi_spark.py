from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .master("local[*]") \
    .appName("yellow_taxi_data") \
    .config("spark.jars.packages", "com.google.cloud.bigdataoss:gcs-connector:hadoop3-2.2.19") \
    .config("spark.hadoop.fs.gs.impl", "com.google.cloud.hadoop.fs.gcs.GoogleHadoopFileSystem") \
    .config("spark.hadoop.fs.AbstractFileSystem.gs.impl", "com.google.cloud.hadoop.fs.gcs.GoogleHadoopFS") \
    .getOrCreate()

data = spark.read.parquet('gs://data_company_taxi_data/yellow_tripdata_2025_01.parquet', inferSchema=True)
#data.printSchema()


df = data.select("VendorID", "tpep_pickup_datetime", "tpep_dropoff_datetime", "trip_distance", "fare_amount", "total_amount", "payment_type")
#print(df.count())

clean_df = df.filter(df['fare_amount'] > 0).filter(df['trip_distance'] > 0).filter(df['tpep_pickup_datetime'].isNotNull()).filter(df['tpep_dropoff_datetime'].isNotNull())
#print(clean_df.count())

#store clean transformed data into GCS storage bucket
clean_df.write.mode("overwrite").parquet('gs://data_company_taxi_data/silver/clean_yellow_tripdata_2025_01')