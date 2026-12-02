import spark_setup
spark=spark_setup.codes()
from pyspark.sql.types import StructType, StructField, StringType, ArrayType, IntegerType
data = [
    ("a", [1, 1, 1, 3]),
    ("b", [1, 2, 3, 4]),
    ("c", [1, 1, 1, 1, 4]),
    ("d", [3])
]
schema = StructType([
    StructField("name", StringType(), True),
    StructField("rank", ArrayType(IntegerType()), True)
])
df = spark.createDataFrame(data, schema)
df.show(truncate=False)
df.printSchema()
###"""(write spark code, list of name of participants who has rank=1 most number of times)"""
#sql way
# df.createTempView(" df_table ")
# spark.sql("""
# WITH explode_cte AS (Select name,explode(rank) as rank from df_table),
#     filter_cte AS (select name, rank from explode_cte where rank = 1 ),
#     count_cte as (Select name,count(rank) as rank_count from filter_cte group by name order by rank_count desc)
#     SELECT name from count_cte where rank_count = (select max(rank_count) from count_cte)
# """).show()

#python way
from pyspark.sql.functions import explode,col,count,rank
from pyspark.sql.window import Window
win_spec=Window.orderBy(col("count_rank").desc())
df_explode=df.withColumn("rank",explode(col("rank")))\
    .filter("rank = 1")\
    .groupBy("name").agg(count('rank').alias('count_rank'))\
    .withColumn("rank",rank().over(win_spec))\
    .filter(" rank = 1 ")\
    .select("name")
df_explode.show()
