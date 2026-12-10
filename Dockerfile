FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt etl.py ./
COPY data/penguins_sample.csv data/
COPY expected/ expected/
COPY tests/ tests/

CMD ["python", "etl.py"]
