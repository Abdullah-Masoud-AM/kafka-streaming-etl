# Small image that already has Python
FROM python:3.12-slim
# Working folder inside the container
WORKDIR /app
# Copy the library list and install it
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
# Copy our code
COPY producer.py .
# -u prints logs immediately
CMD ["python", "-u", "producer.py"]