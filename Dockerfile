FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
WORKDIR /app
COPY sim/ sim/
COPY data/vireon/csv/ data/vireon/csv/
COPY runs/cache/ runs/cache/
COPY runs/eng-hold-s1 runs/eng-hold-s1
COPY runs/brief/ runs/brief/
COPY web/ web/
# The spend log starts empty: the global cap in sim/llm.py then counts only this deployment's own spend.
RUN : > runs/spend.jsonl && mkdir -p /data
ENV PORT=8080 COUNTERPLAY_DEMO_CAP_USD=2.00 TRUST_PROXY=1
EXPOSE 8080
CMD ["python", "-I", "web/server.py"]
