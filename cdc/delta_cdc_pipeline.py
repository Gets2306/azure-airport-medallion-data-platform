from delta.tables import DeltaTable
from pyspark.sql.functions import col

silver_path = "abfss://silver@airportlake/pos_transactions"
updates_path = "abfss://updates@airportlake/pos_updates"

delta_table = DeltaTable.forPath(spark, silver_path)

updates_df = spark.read.format("delta").load(updates_path)

delta_table.alias("target").merge(
    updates_df.alias("source"),
    "target.transaction_id = source.transaction_id"
).whenMatchedUpdateAll() \
 .whenNotMatchedInsertAll() \
 .execute()