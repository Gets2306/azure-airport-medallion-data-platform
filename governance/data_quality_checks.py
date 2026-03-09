from pyspark.sql.functions import col,sum

def check_null_percentage(df):

    total_rows = df.count()

    return df.select([
        (sum(col(c).isNull().cast("int"))/total_rows).alias(c)
        for c in df.columns
    ])

def check_duplicates(df,key):

    return df.groupBy(key).count().filter(col("count")>1)

def validate_amount(df):

    return df.filter(col("amount")<0)