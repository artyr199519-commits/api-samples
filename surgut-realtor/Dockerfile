FROM python:3.11-slim

WORKDIR /app

# deps
COPY backend/requirements.txt /app/backend/requirements.txt
RUN pip install --no-cache-dir -r /app/backend/requirements.txt

# code
COPY backend /app/backend
COPY frontend /app/frontend

ENV PYTHONUNBUFFERED=1
EXPOSE 8000

# Render / Railway / Fly пробрасывают порт через $PORT
CMD ["sh", "-c", "uvicorn backend.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
