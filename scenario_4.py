import spark_setup
spark=spark_setup.codes()



data = [
    (1, "Mark Ray", "AB"),
    (2, "Peter Smith", "CD"),
    (1, "Mark Ray", "EF"),
    (2, "Peter Smith", "GH"),
    (2, "Peter Smith", "CD"),
    (3, "Kate", "IJ")
]

columns = ["customer_id", "customer_name", "address"]

df = spark.createDataFrame(data, columns)

df.show()
###"""(Write a query to list the unique customer names in the custtab table, along with the number of addresses associated with each customer.)"""
# sql way
df.createTempView("df_table")
spark.sql(""" 
        select  customer_id,customer_name,
                collect_set(address) as addresses from df_table 
            group by customer_id,customer_name 
""").show()
# python way
from pyspark.sql.functions import collect_set
df.groupBy("customer_id","customer_name" ).agg(collect_set("address").alias("addresses")).show()