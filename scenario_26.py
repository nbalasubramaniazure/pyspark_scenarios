import spark_setup
spark=spark_setup.codes()
data1 = [
    (1, "A"),
    (2, "B"),
    (3, "C"),
    (4, "D")
]

df1 = spark.createDataFrame(data1, ["id", "name"])

df1.show()
data2 = [
    (1, "A"),
    (2, "B"),
    (4, "X"),
    (5, "F")
]

df2 = spark.createDataFrame(data2, ["id1", "name1"])

df2.show()
# sql way
df1.createOrReplaceTempView("df1")
df2.createOrReplaceTempView("df2")
spark.sql("""
WITH cte AS (
select df1.id,df1.name,df2.id1,df2.name1 from df1 full join df2 on df1.id=df2.id1 )
    SELECT
        case when id is null then id1 else id end as id,
        case when name = name1 then 'match'
             when name != name1 then 'mismatch'
             when id1 is null then 'new in source'
             when id is null then 'new in target'
        end as comment
    FROM cte
""").show()