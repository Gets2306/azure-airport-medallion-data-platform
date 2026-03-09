from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("EventHubBatchIngestion").getOrCreate()

input_path = "abfss://raw@airportlake/events/"
bronze_path = "abfss://bronze@airportlake/events/"

df = spark.read.json(input_path)

df.write.format("delta").mode("append").save(bronze_path)