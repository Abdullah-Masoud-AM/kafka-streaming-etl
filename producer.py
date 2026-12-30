import os
import random
import time
from datetime import datetime
from kafka import KafkaProducer

# Read settings from docker-compose.yaml
server = os.environ["KAFKA_BOOTSTRAP"]
topic = os.environ["TOPIC"]

# Connect to Kafka
producer = KafkaProducer(bootstrap_servers=server)

vehicle_types = ["car", "truck", "van"]

while True:  # run until we stop it
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    vehicle_id = random.randint(10000, 99999)
    vehicle_type = random.choice(vehicle_types)
    plaza_id = random.randint(4000, 4010)

    # One comma-separated line per vehicle
    message = f"{now},{vehicle_id},{vehicle_type},{plaza_id}"
    producer.send(topic, message.encode("utf-8"))  # Kafka needs bytes
    print("Sent:", message)

    time.sleep(1)  # wait one second