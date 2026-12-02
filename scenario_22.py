import spark_setup
spark=spark_setup.codes()
data = [
    (1, "26-May", 100),
    (1, "27-May", 200),
    (1, "28-May", 300),
    (2, "29-May", 400),
    (3, "30-May", 500),
    (3, "31-May", 600)
]
columns = ["pid", "date", "price"]
df = spark.createDataFrame(data, columns)
df.show(truncate=False)
df.printSchema()
#"""(Cumulative sum)"""
# sql way
df.createTempView("df_view")
spark.sql("""
SELECT * ,
    sum(price) over(partition by pid order by date) as new_price
    FROM df_view
    """).show()

# python way
from pyspark.sql.functions import col,sum
from pyspark.sql.window import Window
win_spec=Window.partitionBy("pid").orderBy(col("date"))
df.withColumn("new_price",sum("price").over(win_spec)).show()
