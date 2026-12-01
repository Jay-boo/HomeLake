from pyspark.sql import SparkSession


spark= (
    SparkSession.builder
        .remote("sc://localhost:15002")
        .appName('homelake-metastore-test')
        .getOrCreate()
    )

# spark.sql("CREATE DATABASE IF NOT EXISTS bronze")
print("Database visible by spark")
spark.sql("SHOW DATABASES").show(truncate=False)
spark.stop()

