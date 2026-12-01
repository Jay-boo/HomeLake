from pyspark.sql import SparkSession


spark= (
    SparkSession.builder
        .remote("sc://localhost:15002")
        .appName('homelake-S3A-Smoke-Test')
        .getOrCreate()
    )

path = "s3a://homelake-warehouse/s3a-smoke-test/"
data = [
    (1, "Alice"),
    (2, "Bob"),
    (3, "Charlie"),
]

df = spark.createDataFrame(data, ["id", "name"])

print("Writing test data to MinIO...")
df.write.mode("overwrite").parquet(path)
print("Reading test data from MinIO...")
result = spark.read.parquet(path)

result.show()

print("Number of rows:", result.count())

spark.stop()