import spark_setup
spark=spark_setup.codes()
#"""(We need total marks)"""

data = [
    (123456, "BALASUBRAMANI N", 185, 138, 195, 187, 178,168)
]
columns = [
    "rollno",
    "name",
    "tamil",
    "english",
    "maths",
    "physics",
    "chemistry",
    "biology"
]
df = spark.createDataFrame(data, columns)
df.show()
df.printSchema()
# sql way
df.createTempView("df_table")
spark.sql("""
SELECT * , (tamil+english+maths+physics+chemistry+biology) as total_marks from df_table
""").show()

# python way
from pyspark.sql.functions import expr
df.withColumn("total_marks",expr(" tamil+english+maths+physics+chemistry+biology ")).show()
