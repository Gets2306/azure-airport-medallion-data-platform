from pyspark.sql.functions import col, to_timestamp

bronze_path = "abfss://bronze@airportlake/pos_transactions"
silver_path = "abfss://silver@airportlake/pos_transactions"

df = spark.read.format("delta").load(bronze_path)

clean_df = df.dropDuplicates(["transaction_id"]) \
    .withColumn("transaction_time", to_timestamp(col("timestamp")))

clean_df.write.format("delta") \
    .mode("overwrite") \
    .save(silver_path)