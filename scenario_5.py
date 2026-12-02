import spark_setup
spark=spark_setup.codes()

# Scenerio-5
# Read data from above file into dataframes(df1 and df2).
# Display number of partitions in df1.
# Create a new dataframe df3 from df1, along with a new column salary, and keep it constant 1000
# append df2 and df3, and form df4
# Remove records which have invalid email from df4, emails with @ are considered to be valid.
# Write df4 to a target location, by partitioning on salary.



data = [
    (1, "abc", 31, "abc@gmail.com"),
    (2, "def", 23, "defyahoo.com"),
    (3, "xyz", 26, "xyz@gmail.com"),
    (4, "qwe", 34, "qwegmail.com"),
    (5, "iop", 24, "iop@gmail.com")
]

columns = ["id", "name", "age", "email"]

df1 = spark.createDataFrame(data, columns)

df1.show()


data = [
    (11, "jkl", 22, "abc@gmail.com", 1000),
    (12, "vbn", 33, "vbn@yahoo.com", 3000),
    (13, "wer", 27, "wer", 2000),
    (14, "zxc", 30, "zxc.com", 2000),
    (15, "lkj", 29, "lkj@outlook.com", 2000)
]

columns = ["id", "name", "age", "email", "salary"]

df2 = spark.createDataFrame(data, columns)

df2.show()

num_of_partitions=df1.rdd.getNumPartitions()
print("df1 partitions: ",num_of_partitions)

# sql way
df1.createTempView("df1_table")
df3=spark.sql(""" select *,1000 as salary from  df1_table """)
df3.show()
df3.createTempView("df3_table")
df2.createTempView("df2_table")
df4=spark.sql(""" select * from df3_table union
                  select * from df2_table """)
df4.show()
df4.createTempView("df4_table")
df4_new=spark.sql(""" select * from df4_table where email like '%_@_%' """)
df4_new.show()
# df4_new.write.partitionBy("salary").mode("overwrite").save("path")

# python way
from pyspark.sql.functions import lit
df3=df1.withColumn("salary",lit(1000))
df3.show()
df4=df3.unionByName(df2)
df4.show()
df4=df4.where(" email like '%_@_%' ")
df4.show()
#df4.write.partitionBy("salary").mode("overwrite").save("path")