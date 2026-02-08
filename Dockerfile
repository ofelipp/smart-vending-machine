FROM python:3.14-slim

WORKDIR /app

COPY ./app /app

RUN pip install --upgrade pip && \
    pip3 install --no-cache-dir -r requirements.txt

EXPOSE 8080

# CMD ["python", "main.py"]
CMD ["gunicorn", "--bind", "0.0.0.0:8080", "main:app", "--workers", "4", "--worker-class", "uvicorn.workers.UvicornWorker"]