###"""(For Employee salary greater than 10000 give designation as manager else employee)"""###
from pyspark.sql.functions import when

import spark_setup
spark=spark_setup.codes()

data = [
    (1, "a", 10000),
    (2, "b", 5000),
    (3, "c", 15000),
    (4, "d", 25000),
    (5, "e", 50000),
    (6, "f", 7000)
]

columns = ["emp_id", "name", "salary"]

df = spark.createDataFrame(data, columns)

df.show()
# sql way
df.createTempView(" df_table ")
df1=spark.sql(""" select *,
case when salary > 10000 then 'Manager' else 'Employee' end as Designation
from df_table """)
df1.show()

# python way,
from pyspark.sql.functions import col,lit
df.withColumn("Designation",when(col("salary") > lit(10000) ,"Manager").otherwise("Employee")).show()