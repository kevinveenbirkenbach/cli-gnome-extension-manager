FROM python:3.15-slim

RUN apt-get update \
 && apt-get install -y --no-install-recommends git make \
 && rm -rf /var/lib/apt/lists/*

WORKDIR /src
COPY . /src

RUN pip install --no-cache-dir .

CMD ["sh", "/src/tests/e2e/run.sh"]
