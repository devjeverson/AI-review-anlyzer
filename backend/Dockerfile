FROM python:3.11

WORKDIR /app

COPY requirements.txt .
RUN python -m pip install --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

# By running from the root directory, Python correctly sees 'app' as a top-level package directory.
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]