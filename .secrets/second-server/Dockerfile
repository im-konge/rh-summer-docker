FROM python:3.11-slim

WORKDIR /app

RUN pip install flask requests

RUN apt-get update && \
    apt-get install -y curl

COPY second-server.py .

EXPOSE 5001

CMD ["python3", "second-server.py"]