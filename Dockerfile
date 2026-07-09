FROM python:3.14
WORKDIR /app
RUN pip install psutil
COPY memory_usage.py .
CMD ["python", "-u", "memory_usage.py"]
