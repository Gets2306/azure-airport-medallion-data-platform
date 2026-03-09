from pyspark.sql.functions import col, concat, lit, substring

def mask_email(df):
    return df.withColumn(
        "email_masked",
        concat(substring(col("email"),1,3),lit("***@***"))
    )

def mask_phone(df):
    return df.withColumn(
        "phone_masked",
        concat(lit("XXXXXX"),substring(col("phone"),-4,4))
    )