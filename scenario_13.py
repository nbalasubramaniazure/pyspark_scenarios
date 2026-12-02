import spark_setup
spark=spark_setup.codes()
#"""(We have employee id,employee name, department. Need count of every department employees.)"""

data = [
    (1, "Jhon", "Development"),
    (2, "Tim", "Development"),
    (3, "David", "Testing"),
    (4, "Sam", "Testing"),
    (5, "Green", "Testing"),
    (6, "Miller", "Production"),
    (7, "Brevis", "Production"),
    (8, "Warner", "Production"),
    (9, "Salt", "Production")
]

columns = ["emp_id", "emp_name", "dept"]
df = spark.createDataFrame(data, columns)
df.show(truncate=False)
df.printSchema()
# sql way
df.createTempView("df_table")
spark.sql("""
Select dept,count(*) as total from df_table group by dept order by total desc
""").show()

# python way
from pyspark.sql.functions import count,col
df.groupBy("dept").agg(count('*').alias("total")).orderBy(col("total").desc()).show()