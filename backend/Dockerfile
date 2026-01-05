# syntax=docker/dockerfile:1

# Set exact Python version
ARG PYTHON_VERSION=3.12

FROM python:${PYTHON_VERSION}-slim

# Sets Python
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set app working dir
WORKDIR /app

# Create a non-privileged user that the app will run under.
ARG UID=10001
RUN adduser \
    --disabled-password \
    --home "/nonexistent" \
    --shell "/sbin/nologin" \
    --no-create-home \
    --uid "${UID}" \
    appuser

# Switch to the non-privileged user to run the application.
USER appuser

# Copy the source code into the container.
COPY app.py .

# Expose the port that the application listens on.
EXPOSE 8080

# Run the application.
CMD ["python3", "app.py"]