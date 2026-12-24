FROM python:3.14-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 EDUTRACK_HOST=0.0.0.0
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && useradd --create-home learner \
    && mkdir /app/data && chown learner:learner /app/data
COPY app.py database.py assistant.py lessons.py ./
COPY static/ static/
COPY templates/ templates/
COPY sql/ sql/
USER learner
EXPOSE 5000
HEALTHCHECK --interval=20s --timeout=4s --start-period=10s --retries=3 \
 CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:5000/health', timeout=3)"
CMD ["python", "app.py"]
