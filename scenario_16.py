import spark_setup
spark=spark_setup.codes()
#"""(Remove duplicates)"""

data = [
    (1, "Jhon", "Testing", 5000),
    (2, "Tim", "Development", 6000),
    (3, "Jhon", "Development", 5000),
    (4, "Sky", "Prodution", 8000)
]
columns = ["id", "name", "dept", "salary"]
df = spark.createDataFrame(data, columns)
df.show(truncate=False)
df.printSchema()

#sql way
df.createTempView("df_table")
spark.sql("""
WITH row_number_cte AS(
select *,row_number() over( partition by name order by id ) as rn from df_table 
)
select id,name,dept,salary from row_number_cte where rn=1 order by id
""").show()

# python way
from pyspark.sql.functions import col,row_number
from pyspark.sql.window import Window
win_spec=Window.partitionBy("name").orderBy(col("id"))
df.withColumn("rn",row_number().over(win_spec)).filter(" rn =1 ").drop("rn").show()
