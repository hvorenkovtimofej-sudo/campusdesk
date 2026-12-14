FROM python:3.12-slim
WORKDIR /app
COPY app.py domain.py storage.py ./
ENV HOST=0.0.0.0 DB_PATH=/data/requests.sqlite3
RUN mkdir /data
EXPOSE 8000
CMD ["python", "app.py"]
