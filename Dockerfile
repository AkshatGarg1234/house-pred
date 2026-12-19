FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY model.pkl .
COPY predict.py .
COPY predict.csv .

CMD ["python", "-u", "predict.py"]
