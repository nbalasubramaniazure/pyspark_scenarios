import spark_setup

spark=spark_setup.codes()


from pyspark.sql.types import StructType, StructField, IntegerType, StringType

data = [
    (1111, "2021-01-15", 10),
    (1111, "2021-01-16", 15),
    (1111, "2021-01-17", 30),
    (1112, "2021-01-15", 10),
    (1112, "2021-01-15", 20),
    (1112, "2021-01-15", 30)
]

schema = StructType([
    StructField("sensor_id", IntegerType(), True),
    StructField("time", StringType(), True),
    StructField("values", IntegerType(), True)
])

df = spark.createDataFrame(data, schema)
df.show()

# sql way
# df.createTempView("df_table")
# df_lead=spark.sql(""" select *,
# lead(values) over(partition By sensor_id order by time,values) as lead_values
# from df_table""")
# df_lead.show()
# df_lead.createTempView("df_lead")
# spark.sql("""select sensor_id,time,
#            (lead_values - values) as values
#            from df_lead where lead_values is not null """).show()
# python way
from pyspark.sql.functions import lead,col
from pyspark.sql.window import Window
win_spec=Window.partitionBy("sensor_id").orderBy(["time","values"])
df_lead1=df.withColumn("lead_values",lead("values").over(win_spec)).filter(col("lead_values").isNotNull())
df_final=df_lead1.withColumn("values",col("lead_values")-col("values")).drop("lead_values")
df_final.show()

