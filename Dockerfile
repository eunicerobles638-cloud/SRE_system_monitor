FROM python:3.11-slim
WORKDIR /app
RUN pip install --no-cache-dir psutil
COPY monitor.py .
CMD ["python", "monitor.py"]
