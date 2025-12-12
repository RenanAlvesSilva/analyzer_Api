FROM python:3.12-slim


ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    TZ=America/Sao_Paulo \
    UV_PROJECT_ENV=/app/.venv


WORKDIR /app



RUN pip install --no-cache-dir uv


COPY pyproject.toml uv.lock  ./


RUN uv sync --frozen 


COPY . .


EXPOSE 8000

CMD ["uv", "run", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
