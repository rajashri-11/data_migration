import sys
import yaml
from pyspark.sql import SparkSession

# Load config file
with open('/tmp/pipeline.yml', 'r') as file:
    config = yaml.safe_load(file)

bucket = config['pipeline']['bucket']
raw_path = config['pipeline']['raw_path']
processed_path = config['pipeline']['processed_path']

spark = SparkSession.builder.appName("ETL").getOrCreate()

# Read raw data
df = spark.read.parquet(f"s3://{bucket}/{raw_path}")

# Remove nulls
df = df.dropna()

# Remove duplicates
df = df.dropDuplicates(["id"])

# Rename column
df = df.withColumnRenamed("userid", "userId")

# Write processed data
df.write.mode("overwrite").parquet(f"s3://{bucket}/{processed_path}")

print("ETL Job Completed Successfully")