import spark_setup

spark=spark_setup.codes()
data = [
    ("001", "Monika", "Arora", 100000, "2014-02-20 09:00:00", "HR"),
    ("002", "Niharika", "Verma", 300000, "2014-06-11 09:00:00", "Admin"),
    ("003", "Vishal", "Singhal", 300000, "2014-02-20 09:00:00", "HR"),
    ("004", "Amitabh", "Singh", 500000, "2014-02-20 09:00:00", "Admin"),
    ("005", "Vivek", "Bhati", 500000, "2014-06-11 09:00:00", "Admin")
]
from pyspark.sql.types import StructType,StructField,IntegerType,StringType,TimestampType
columns=StructType([
    StructField("worker_id",StringType  (),False),
    StructField("firstname",StringType(),False),
    StructField("lastname",StringType(),False),
    StructField("salary",IntegerType(),False),
    StructField("joining_date",StringType(),False),
    StructField("department",StringType(),False),

])
df=spark.createDataFrame(data,columns)
from pyspark.sql.functions import to_timestamp
dff=df.withColumn("joining_date",to_timestamp("joining_date"))
dff.show()
# sql way
dff.createTempView("dff_table")
spark.sql("""
select
    dff_1.worker_id,
    dff_1.firstname,
    dff_1.lastname,
    dff_1.salary,
    dff_1.joining_date,
    dff_1.department
    From dff_table as dff_1
        JOIN dff_table as dff_2
        ON dff_1.worker_id != dff_2.worker_id
            and dff_1.salary = dff_2.salary

""").show()

# python way

dff_1=dff.alias("dff_1")
dff_2=dff.alias("dff_2")

dff_join=dff_1.join(dff_2,(dff_1.worker_id != dff_2.worker_id) & (dff_1.salary == dff_2.salary),"inner").select(dff_1["*"])
dff_join.show()

