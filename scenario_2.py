import spark_setup

spark=spark_setup.codes()


data = [
    (1, "1-Jan", "Ordered"),
    (1, "2-Jan", "dispatched"),
    (1, "3-Jan", "dispatched"),
    (1, "4-Jan", "Shipped"),
    (1, "5-Jan", "Shipped"),
    (1, "6-Jan", "Delivered"),
    (2, "1-Jan", "Ordered"),
    (2, "2-Jan", "dispatched"),
    (2, "3-Jan", "shipped")
]
from pyspark.sql.types import StructType, StructField, IntegerType, StringType
schema = StructType([
    StructField("orderid", IntegerType(), True),
    StructField("statusdate", StringType(), True),
    StructField("status", StringType(), True)
])

df = spark.createDataFrame(data, schema)
df.show()
#"""(Need the dates when the status gets changed like ordered to dispatched)"""
df.createTempView("df_table")
#sql way
spark.sql(" select * from df_table where status ='dispatched' ").show()

#python way
df.where(" status = 'dispatched' ").show()