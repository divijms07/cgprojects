from pyspark.sql import SparkSession
from pyspark.sql.functions import window, avg
from pyspark.sql.types import StructType, StructField, StringType, TimestampType, DoubleType, IntegerType

spark = SparkSession.builder.appName("StockIntradayAggregation").getOrCreate()

# Define schema
schema = StructType([
    StructField("trade_time", TimestampType(), True),
    StructField("ticker", StringType(), True),
    StructField("price", DoubleType(), True),
    StructField("volume", IntegerType(), True)
])

# Load CSV
df = spark.read.csv("stock_trades.csv", header=True, schema=schema)

# Aggregate every 15 minutes
aggregated = df.groupBy(
    window("trade_time", "15 minutes"),
    "ticker"
).agg(
    avg("price").alias("avg_price"),
    avg("volume").alias("avg_volume")
)

aggregated.show(truncate=False)
