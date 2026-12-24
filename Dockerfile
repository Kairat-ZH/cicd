FROM python:3.12-slim
WORKDIR /app
COPY app.py .
ENV HOST=0.0.0.0
USER nobody
EXPOSE 8080
CMD ["python", "app.py"]
