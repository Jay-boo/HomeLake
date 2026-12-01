
from pyspark.sql import SparkSession

# --------------------------------------------------
# 1. Connect to the HomeLake Spark Connect server
# --------------------------------------------------

spark = (
    SparkSession.builder
    .remote("sc://localhost:15002")
    .appName("HomeLake-Hive-Delta-Test")
    .getOrCreate()
)

spark.sql("DROP DATABASE bronze CASCADE")

try:
    # --------------------------------------------------
    # 2. Create a database in the Hive catalog
    # --------------------------------------------------

    database = "homelake_demo"
    table = "events"
    full_table_name = f"{database}.{table}"

    print(f"Creating database: {database}")

    spark.sql(f"""
        CREATE DATABASE IF NOT EXISTS {database}
    """)

    # --------------------------------------------------
    # 3. Create a managed Delta table
    # --------------------------------------------------

    # Drop the previous test table so the script
    # can be executed repeatedly without duplicates.
    spark.sql(f"DROP TABLE IF EXISTS {full_table_name}")

    print(f"Creating managed Delta table: {full_table_name}")

    spark.sql(f"""
        CREATE TABLE {full_table_name} (
            id BIGINT,
            event_name STRING,
            amount DOUBLE
        )
        USING DELTA
    """)

    # --------------------------------------------------
    # 4. Insert sample data
    # --------------------------------------------------

    print("Inserting sample data...")

    spark.sql(f"""
        INSERT INTO {full_table_name}
        VALUES
            (1, 'order_created', 120.50),
            (2, 'order_paid', 120.50),
            (3, 'order_shipped', 120.50)
    """)

    # --------------------------------------------------
    # 5. Read the table through the Hive catalog
    # --------------------------------------------------

    print("Reading table...")

    spark.sql(f"""
        SELECT * FROM {full_table_name}
    """).show(truncate=False)

    # --------------------------------------------------
    # 6. Inspect Delta table metadata
    # --------------------------------------------------

    print("Inspecting Delta table location...")

    spark.sql(f"""
        DESCRIBE DETAIL {full_table_name}
    """).select(
        "format",
        "location",
        "numFiles",
        "sizeInBytes"
    ).show(truncate=False)

    print("HomeLake Hive + Delta test completed successfully.")

finally:
    spark.stop()
