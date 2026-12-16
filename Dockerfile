FROM python:3.12-slim

WORKDIR /app

COPY supraja-src/supraja-app.py .

EXPOSE 8080

CMD ["python", "-u", "supraja-app.py"]
