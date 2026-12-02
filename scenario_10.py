import spark_setup
spark=spark_setup.codes()
from pyspark.sql.types import StructType, StructField, IntegerType, StringType
data = [
    (1, 300, "31-Jan-2021"),
    (1, 400, "28-Feb-2021"),
    (1, 200, "31-Mar-2021"),
    (2, 1000, "31-Oct-2021"),
    (2, 900, "31-Dec-2021")
]
schema = StructType([
    StructField("emp_id", IntegerType(), True),
    StructField("commission_amt", IntegerType(), True),
    StructField("month_last_date", StringType(), True)
])
df = spark.createDataFrame(data, schema)
df.show(truncate=False)
df.printSchema()
#sql way

df.createOrReplaceTempView("df_table")
spark.sql("""
WITH rank_cte AS
(select *,
rank() over(partition by emp_id order by  month_last_date desc) as rank from df_table)
    SELECT emp_id,commission_amt,month_last_date
    From rank_cte where  rank = 1
""").show()

#python way
from pyspark.sql.functions import col,rank
from pyspark.sql.window import Window
win_spec=Window.partitionBy("emp_id").orderBy(col("month_last_date").desc())
df.withColumn("rank",rank().over(win_spec))\
    .filter("rank = 1")\
    .select("emp_id","commission_amt","month_last_date").show()