from pyspark.sql.functions import sum, count

silver_path = "abfss://silver@airportlake/pos_transactions"
gold_path = "abfss://gold@airportlake/retail_metrics"

df = spark.read.format("delta").load(silver_path)

retail_metrics = df.groupBy("store_id","airport_code") \
    .agg(
        sum("amount").alias("total_sales"),
        count("transaction_id").alias("transactions")
    )

retail_metrics.write \
    .format("delta") \
    .partitionBy("airport_code") \
    .mode("overwrite") \
    .save(gold_path)