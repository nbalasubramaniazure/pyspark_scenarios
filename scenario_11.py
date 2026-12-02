import spark_setup
spark=spark_setup.codes()
from pyspark.sql.types import StructType, StructField, IntegerType, StringType
# Define schema
schema = StructType([
    StructField("emp_id", IntegerType(), True),
    StructField("emp_name", StringType(), True),
    StructField("salary", IntegerType(), True)
])
# Define data
data = [
    (1, "Jhon", 5000),
    (2, "Tim David", 12000),
    (3, "Json Bhrendroff", 7000),
    (4, "Jordon", 8000),
    (5, "Green", 14000),
    (6, "Brewis", 10000)
]
# Create DataFrame
df = spark.createDataFrame(data, schema)
# Display DataFrame
df.show()
# """(I have a table called Emp_table,
# it has 3 columns, Emp name, emp ID , salary
# in this I want to get salaries that are >10000 as Grade A,
# 5000-10000 as grade B and < 5000 as Grade C, write an SQL query)"""

# sql way

df.createTempView("df_table")
spark.sql("""
SELECT *,
CASE WHEN salary > 10000 THEN 'A'
     WHEN salary > 5000  then 'B'
     ELSE 'C' END as grade
FROM df_table
""").show()

#python way
from pyspark.sql.functions import col,when,lit
df.withColumn("grade",when(col("salary") > lit(10000),lit('A'))\
              .when(col("salary") >= lit(5000),lit('B')).otherwise(lit('C'))).show()