# Deployability (course Day 5): container -> Cloud Run in one command.
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
ENV PORT=8080
# adk api_server serves the agent over HTTP; Cloud Run injects $PORT.
CMD ["sh", "-c", "adk api_server --host 0.0.0.0 --port ${PORT} kisan_mitra"]
