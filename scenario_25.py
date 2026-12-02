import spark_setup
spark=spark_setup.codes()

#python way
from pyspark.sql.types import *

schema = StructType([
    StructField("emp_no", IntegerType(), True),
    StructField("emp_name", StringType(), True),
    StructField("dep", StringType(), True),
    StructField("_corrupt_record", StringType(), True)
])
# normal spark read
print("normal read with default permissive mode")
df=spark.read.format("csv").option("header","true")\
    .schema(schema) .load("employee_bad_records.csv")
df.show(truncate=False)

#spark read with permissive mode
# we have to define schema else it will infer the schema , will not produce _corrupt_record column
print("permissive mode")
df=spark.read.format("csv").option("mode","permissive").schema(schema)\
    .option("header","true")\
    .load("employee_bad_records.csv")
df.show(truncate=False)
print("DROPMALFORMED mode")

df=spark.read.format("csv").option("mode","DROPMALFORMED").schema(schema) \
    .option("header","true") \
    .load("employee_bad_records.csv")
df.show(truncate=False)
print("FAILFAST mode")

df=spark.read.format("csv").option("mode","FAILFAST").schema(schema) \
    .option("header","true") \
    .load("employee_bad_records.csv")
df.show(truncate=False)