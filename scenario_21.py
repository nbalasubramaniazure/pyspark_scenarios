import spark_setup
spark=spark_setup.codes()
data = [
    ("SEA", "SF", 300),
    ("CHI", "SEA", 2000),
    ("SF", "SEA", 300),
    ("SEA", "CHI", 2000),
    ("SEA", "LND", 500),
    ("LND", "SEA", 500),
    ("LND", "CHI", 1000),
    ("CHI", "NDL", 180)
]
columns = ["from", "to", "dist"]
df = spark.createDataFrame(data, columns)
df.show(truncate=False)
df.printSchema()
#""" (The round trip distance should be calculated using spark or SQL.) """
# sql way

df.createTempView("df_table")
spark.sql("""
WITH round_trip_cte AS (SELECT 
    least(from,to) as from, 
    greatest(from,to) as to,
    dist,
    sum(dist) as roundtrip_dist,
    count(*) as roundtrip_count
FROM df_table
    group by least(from,to), greatest(from,to) ,dist)
    Select from,to,roundtrip_dist from round_trip_cte where roundtrip_count > 1
""").show()

#python way