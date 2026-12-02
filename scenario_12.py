import spark_setup
spark=spark_setup.codes()

data = [
    ("Renuka1992@gmail.com", "9856765434"),
    ("anbu.arasu@gmail.com", "9844567788")
]
columns = ["email", "mobile"]
df = spark.createDataFrame(data, columns)
df.show(truncate=False)
# df.printSchema()

# sql way
df.createTempView("df_table")
spark.sql("""
WITH personal_cte as (
    SELECT split(email, '@') as email, mobile
                      FROM df_table),
    masking_cte AS      (
        SELECT
            concat(substring(email[0],1,1),
                    repeat('*',length(email[0])-3),
                    substring(email[0],length(email[0])-1,2)) as user_name,
            concat(substring(email[1],1,3),repeat('*',length(email[1])-3)) as host_name,
            concat(substring(mobile,1,2),
                    repeat('*',length(mobile)-5),
                    substring(mobile,length(mobile)-2,3) )as mobile
from personal_cte)
    SELECT concat(user_name,'@',host_name) as email,
        mobile from masking_cte

 """).show(truncate=False)

#python way
from pyspark.sql.functions import substring, split,col,lit,repeat,length,concat,expr

df_split=df.withColumn("email",split(col("email"),'@'))
df_split.show()
df_masking=df_split.withColumn("user",concat(substring(col("email")[0],1,1),\
                         expr(" repeat('*',length(email[0])-3) " ),\
                         expr("substring(email[0],length(email[0])-1,2)") ))\
    .withColumn("host",concat(substring(col("email")[1],1,3),\
                              expr(" repeat('*',length(email[1])-3) ") ))\
    .withColumn("mobile",concat(substring(col("mobile"),1,2),\
                                expr(" repeat('*',length(mobile)-5) "),
                                expr(" substring(mobile,length(mobile)-2,3)")
                            ))\
    .withColumn("email",concat(col("user"),lit('@'),col("host")))\
    .drop("user","host")

df_masking.show()
