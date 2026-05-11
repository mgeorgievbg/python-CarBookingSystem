
FROM python:3.12

WORKDIR /app

COPY requirements.txt .

ADD main.py .

RUN pip install -r requirements.txt

COPY ./app ./app

CMD ["python", "./app/main.py"]
