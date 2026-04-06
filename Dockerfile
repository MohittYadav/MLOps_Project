FROM python:3.11-slim

WORKDIR /app

ENV PYTHONUNBUFFERED=1

# Install runtime deps first (cacheable)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project and install editable package 
COPY . .
RUN pip install --no-cache-dir -e .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]