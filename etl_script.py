import pandas as pd
import psycopg2
import boto3
import datetime

# connect to database
conn = psycopg2.connect(host="localhost",database="etl_db",user="postgres",password="postgres123")

# Read data from database
query = "SELECT * FROM employees"
df = pd.read_sql(query, conn)
print("Data from Database:")
print(df)

#  to CSV
file_name = "employees.csv"
df.to_csv(file_name, index=False)
# Generate date partitions
today = datetime.datetime.today()
year = today.strftime("%Y")
month = today.strftime("%m")
day = today.strftime("%d")

# Upload to S3 with partition
s3 = boto3.client("s3")
bucket_name = "etl-bucket-2026"
s3_key = f"year={year}/month={month}/day={day}/employees.csv"
s3.upload_file(file_name, bucket_name, s3_key)
print("File uploaded to S3 successfully with date partition!")
