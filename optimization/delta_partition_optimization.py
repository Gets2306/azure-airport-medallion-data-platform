gold_path="abfss://gold@airportlake/retail_metrics"

spark.sql(f"""
OPTIMIZE delta.`{gold_path}`
ZORDER BY (store_id)
""")