# Kafka Streaming ETL Pipeline

## Project Overview
This project implements a real-time data streaming pipeline using Apache Kafka, Python, Docker, and MySQL.

It simulates vehicle traffic data and streams it through Kafka, where a Python consumer processes the incoming messages and stores them in a MySQL database.

## Architecture
1. **Data Producer:** Generates simulated vehicle traffic data using Python.
2. **Apache Kafka:** Receives and streams messages through the `toll` topic.
3. **Data Consumer:** Reads messages from Kafka and processes them.
4. **MySQL:** Stores the processed data for further analysis.

## Technologies Used
- Python
- Apache Kafka
- MySQL
- Docker & Docker Compose
- Linux / Bash

## How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/Abdullah-Masoud-AM/kafka-streaming-etl.git
   ```

2. Navigate to the project directory:
   ```bash
   cd kafka-streaming-etl
   ```

3. Create a `.env` file based on `.env.example` and configure your MySQL password.

4. Start the services:
   ```bash
   docker compose up -d --build
   ```

5. Check running containers:
   ```bash
   docker compose ps
   ```

## Verify the Data

Check the number of records stored in MySQL:

```bash
docker compose exec mysql mysql -uroot -p -D tolldata -e "SELECT COUNT(*) FROM livetolldata;"
```

## Project Resources

- **GitHub Repository:** https://github.com/Abdullah-Masoud-AM/kafka-streaming-etl
- **Docker Hub:** https://hub.docker.com/repository/docker/abdullah0155/kafka-streaming-etl/general

## Learning Objectives
- Understanding real-time data streaming.
- Working with Kafka producers and consumers.
- Containerizing Python applications with Docker.
- Managing multi-container applications using Docker Compose.
- Storing streaming data in MySQL.

## Author
**Abdullah Masoud**
