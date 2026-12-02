import spark_setup
spark=spark_setup.codes()

data = [
    ("India",),
    ("Pakistan",),
    ("SriLanka",)
]

columns = ["teams"]
df = spark.createDataFrame(data, columns)
df.show()
# sql way
# df.createTempView("df_table")
# spark.sql("""
# WITH country_cte AS
# ( select t1.teams as team1,t2.teams as team2 from df_table as t1
#     LEFT JOIN  df_table as t2
#     ON t1.teams != t2.teams ),
#     unigue_country_cte AS
#     (
#     SELECT least(team1,team2) as team1,greatest(team1,team2) as team2
#         from country_cte
#     ),
#     matches_cte as
#             (
#             Select * from unigue_country_cte group by team1,team2 order by team1
#     )
#     SELECT concat(team1,' Vs ',team2) as matches from matches_cte
#
#     """).show()

# python way
from pyspark.sql.functions import col,least,greatest,concat,lit
df1=df.select(col("teams").alias("team1")).alias("df1")
df2=df.select(col("teams").alias("team2")).alias("df2")

df_self_join=df1.join(df2,df1.team1 != df2.team2,"left")
df_self_join.show()
df_least_greatest=df_self_join.withColumn("team_least",least(col("team1"),col("team2")))\
    .withColumn("team_greatest",greatest(col("team1"),col("team2"))) \
    .select("team_least","team_greatest").distinct()
df_least_greatest.show()
df_matches=df_least_greatest.select(concat(col("team_least"),lit(' Vs '),col("team_greatest")).alias("matches"))
df_matches.show()
df_matches=df_least_greatest.selectExpr(" concat(team_least,' Vs ',team_greatest) as matches")
df_matches.show()