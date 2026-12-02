import spark_setup
spark=spark_setup.codes()
data = [
    (1, "home"),
    (1, "products"),
    (1, "checkout"),
    (1, "confirmation"),
    (2, "home"),
    (2, "products"),
    (2, "cart"),
    (2, "checkout"),
    (2, "confirmation"),
    (2, "home"),
    (2, "products")
]
columns = ["user_id", "page"]
df = spark.createDataFrame(data, columns)
df.show()
df.printSchema()

#sql way
df.createTempView("df")
spark.sql("""
SELECT user_id
     ,collect_list(page) as pages 
FROM df group by user_id""").show(truncate=False)

#python way
from pyspark.sql.functions import col,collect_list
df.groupBy("user_id").agg(collect_list(col("page")).alias("pages"))\
    .show(truncate=False)