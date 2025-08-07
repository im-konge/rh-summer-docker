FROM python:3.11-slim

WORKDIR /app

RUN pip install flask

RUN apt-get update && \
    apt-get install -y curl

COPY server.py .

EXPOSE 5000

CMD ["python3", "server.py"]