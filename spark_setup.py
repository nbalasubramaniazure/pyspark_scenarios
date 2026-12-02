import sys
import os

from pyspark.sql.session import SparkSession


def codes():

    spark=SparkSession.builder.getOrCreate()
    spark.sparkContext.setLogLevel("WARN")

    python_path = sys.executable
    os.environ['PYSPARK_PYTHON'] = python_path
    os.environ['JAVA_HOME'] = r'C:\Users\Tech Zone\.jdks\corretto-1.8.0_492'

    return spark