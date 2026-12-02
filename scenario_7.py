import spark_setup

spark=spark_setup.codes()

data = [
    (1, 100, 2010, 25, 5000),
    (2, 100, 2011, 16, 5000),
    (3, 100, 2012, 8, 5000),
    (4, 200, 2010, 10, 9000),
    (5, 200, 2011, 15, 9000),
    (6, 200, 2012, 20, 7000),
    (7, 300, 2010, 20, 7000),
    (8, 300, 2011, 18, 7000),
    (9, 300, 2012, 20, 7000)
]

columns = ["sale_id", "product_id", "year", "quantity", "price"]

df = spark.createDataFrame(data, columns)

df.show()

# sql way
df.createTempView("df_table")
spark.sql(""" 
          WITH sales_cte AS 
        (select *,
             rank() over(partition by year order by quantity desc) as rank
         from df_table )
            select
                sale_id,
                product_id,
                year,
                quantity,
                price 
              FROM sales_cte where rank = 1
    """).show()

# python way
from pyspark.sql.window import Window
from pyspark.sql.functions import col,rank
win_spec=Window.partitionBy("year").orderBy(col("quantity").desc())
df.withColumn("rank",rank().over(win_spec)).filter(" rank = 1 ").drop("rank").show()