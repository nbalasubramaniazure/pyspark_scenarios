import spark_setup
spark=spark_setup.codes()
from pyspark.sql import SparkSession
# DataFrame 1
data1 = [
    (1, 5),
    (2, 6),
    (3, 5),
    (3, 6),
    (1, 6)
]
columns1 = ["customer_id", "product_key"]
df1 = spark.createDataFrame(data1, columns1)
df1.show()
# DataFrame 2
data2 = [
    (5,),
    (6,)
]
columns2 = ["product_key"]
df2 = spark.createDataFrame(data2, columns2)
df2.show()
#sql way
df1.createOrReplaceTempView("df1")
df2.createOrReplaceTempView("df2")
spark.sql("""
WITH product_cte AS (
    SELECT count(distinct product_key) as product_count FROM df2 ),
customer_cte AS (
    SELECT customer_id, count(distinct product_key) as product_count
    FROM df1    group by customer_id
)
    SELECT customer_id FROM  customer_cte 
WHERE product_count=(select product_count from product_cte) 
""").show()
