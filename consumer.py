import os
import mysql.connector
from kafka import KafkaConsumer

# Connect to MySQL using the settings from docker-compose.yaml
db = mysql.connector.connect(
    host=os.environ["MYSQL_HOST"],
    user=os.environ["MYSQL_USER"],
    password=os.environ["MYSQL_PASSWORD"],
    database=os.environ["MYSQL_DATABASE"],
)
cursor = db.cursor()  # the object that runs SQL

# Connect to Kafka
consumer = KafkaConsumer(
    os.environ["TOPIC"],
    bootstrap_servers=os.environ["KAFKA_BOOTSTRAP"],
    group_id="toll-loader",        # lets Kafka remember our position
    auto_offset_reset="earliest",  # first run: start from the oldest message
    enable_auto_commit=False,      # we confirm messages ourselves
)

sql = """INSERT INTO livetolldata
         (timestamp, vehicle_id, vehicle_type, toll_plaza_id)
         VALUES (%s, %s, %s, %s)"""

for message in consumer:  # waits for new messages
    row = message.value.decode("utf-8").split(",")  # Extract and transform
    cursor.execute(sql, row)                        # Load
    db.commit()        # save in MySQL
    consumer.commit()  # then tell Kafka it's processed
    print("Saved:", row)