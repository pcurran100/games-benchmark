# scbench v0.1 container (portable alternative to ./setup.sh).
#   docker build -t scbench .
#   docker run --rm -e ANTHROPIC_API_KEY scbench python -m scbench eval --config configs/pilot_v01.yaml
#   docker run --rm -v "$PWD/results:/app/results" -e ANTHROPIC_API_KEY scbench \
#          python -m scbench eval --config configs/pilot_v01.yaml --yes      # keep results on the host
FROM python:3.14-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
ENV PYTHONPATH=/app
CMD ["python", "-m", "pytest", "-q", "tests/"]
