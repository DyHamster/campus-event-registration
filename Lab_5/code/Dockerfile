FROM python:3.12-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
RUN mkdir -p /data && chown 10001:10001 /data
COPY campus_events/ ./campus_events/
USER 10001:10001
VOLUME ["/data"]
EXPOSE 8080
CMD ["python", "-m", "campus_events.api"]
