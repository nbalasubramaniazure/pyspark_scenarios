import spark_setup
spark=spark_setup.codes()
data = [
    ("The Social Dilemma",)
]
columns = ["word"]
df = spark.createDataFrame(data, columns)
df.show(truncate=False)
#sql way
df.createTempView("df_table")
spark.sql("""
WITH splitted_word_cte AS (
select split(word,' ') as splitted_word from df_table ),
    reverse_word_cte AS (
       SELECT concat_ws(' ',
                reverse(splitted_word[0]),
                reverse(splitted_word[1]),
                reverse(splitted_word[2])
                ) as reverse_word FROM splitted_word_cte
    )
    select reverse_word from reverse_word_cte
""").show()

#python way
from pyspark.sql.functions import split,col,concat_ws,reverse
df_word_split=df.withColumn("splitted_word",split(col("word"),' '))
df_word_split.show()
df_reverse_words=df_word_split.withColumn("reverse Word",\
            concat_ws(' ',reverse(col("splitted_word")[0]), \
                      reverse(col("splitted_word")[1]),
                      reverse(col("splitted_word")[2]))).select("reverse Word")
df_reverse_words.show()