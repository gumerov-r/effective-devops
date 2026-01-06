## Effective DevOps

#This is test project. Compose sample application with Docker and Docker Compose.

### NGINX proxy with Python backend

Project structure:
```
.
├── backend
│   ├── Dockerfile
│   └── app.py
├── docker-compose.yml
├── proxy
│   └── nginx.conf
└── README.md
```

[`docker-compose.yml`](docker-compose.yml)
```
services:
  backend:
    build: ./backend
    container_name: test-app-backend
    networks:
        - test-app-network

  nginx:
    image: "nginx:mainline"
    volumes:
      - type: bind
        source: ./nginx/nginx.conf
        target: /etc/nginx/conf.d/default.conf
        read_only: true
    ports:
      - 80:80
    depends_on:
      - backend
    container_name: nginx-proxy
    networks:
        - test-app-network

networks:
    test-app-network:
        driver: bridge
```

[`Dockerfile`](Dockerfile)
```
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
```

The compose file defines an application with two services `nginx` and `backend`.
When deploying the application, docker compose maps port 80 of the frontend \
service container (NGINX) to the same port of the host as specified in the file.
Make sure port 80 on the host is not already in use.
How it works:
Host:80 → Container:8080 → NGINX:8080 → backend:8080.

## Deploy with docker compose

```
$ docker compose up -d
[+] Running 3/3
 ✔ Network test-app_test-app-network  Created	0.1s
 ✔ Container test-app-backend         Started	0.5s
 ✔ Container nginx-proxy              Started	0.6s

```

## Expected result

Listing containers must show two containers running and the port mapping as below:
```
$ docker compose ps
NAME               IMAGE              COMMAND                  SERVICE   CREATED         STATUS         PORTS
nginx-proxy        nginx:mainline     "/docker-entrypoint.…"   nginx     5 minutes ago   Up 5 minutes   0.0.0.0:80->80/tcp, [::]:80->80/tcp
test-app-backend   test-app-backend   "python3 app.py"         backend   5 minutes ago   Up 5 minutes   8080/tcp
```

After the application starts, navigate to `http://localhost` in your web browser or run:
```
$ curl http://localhost
Hello from Effective Mobile!
```

Stop and remove the containers
```
$ docker compose down
```