FROM python:3.9

WORKDIR /app

COPY . /app

RUN pip install pandas sqlalchemy pymysql

CMD ["python", "etl.py"]
