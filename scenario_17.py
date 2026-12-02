import spark_setup
spark=spark_setup.codes()

# DataFrame 1
data1 = [
    (1, "Tim", 24, "Kerala", "India"),
    (2, "Asman", 26, "Kerala", "India")
]

columns1 = ["emp_id", "name", "age", "state", "country"]
df1 = spark.createDataFrame(data1, columns1)
df1.show()
# DataFrame 2
data2 = [
    (1, "Tim", 24, "Comcity"),
    (2, "Asman", 26, "bimcity")
]
columns2 = ["emp_id", "name", "age", "address"]
df2 = spark.createDataFrame(data2, columns2)
df2.show()
# sql way
df1.createTempView("df1_table")
df2.createTempView("df2_table")
spark.sql("""
select 
    df1.emp_id, df1.name, df1.age, df1.state, df1.country,df2.address from df1_table as df1
    inner join df2_table as df2 ON df1.emp_id = df2.emp_id
""").show()

# python way
df_join=df1.join(df2,df1.emp_id==df2.emp_id,"inner")\
    .select(df1.emp_id,df1.name,df1.age,df1.state,df1.country,df2.address)
df_join.show()
