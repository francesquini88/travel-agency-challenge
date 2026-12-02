FROM python:3.13-slim
WORKDIR /app
RUN pip install --no-cache-dir uv
COPY pyproject.toml .
RUN uv sync --no-dev --no-install-project
COPY . .
RUN find app partners migrations scripts tests -type f -name '*.py' -exec chmod 644 {} +
ENV PATH="/app/.venv/bin:$PATH"
CMD ["uvicorn","app.main:app","--host","0.0.0.0","--port","8000"]
