from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("BronzeIngestion").getOrCreate()

input_path = "abfss://raw@airportlake/pos/"
bronze_path = "abfss://bronze@airportlake/pos_transactions"

df = spark.read.json(input_path)

df.write.format("delta") \
    .mode("append") \
    .save(bronze_path)