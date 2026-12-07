FROM python:slim

WORKDIR /app

COPY pyproject.toml README.md ./
COPY fixit/ ./fixit/

RUN pip install --no-cache-dir .

ENTRYPOINT ["fixit"]
