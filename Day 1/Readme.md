# 🐳 Docker Learning – Day 1

This repository contains my hands-on learning and practice with Docker fundamentals, image creation, containers, and storage concepts.

---

## 🚀 Topics Covered

### 🔹 1. Docker Basics
- What is Docker
- Containers vs Virtual Machines
- Images vs Containers
- Docker architecture basics

---

### 🔹 2. Basic Docker Commands

```bash
docker --version
docker images
docker ps
docker ps -a
docker run nginx

3. Running Containers
Run container in detached mode
Port mapping
Interactive mode
docker run -d -p 8080:80 nginx
docker run -it ubuntu bash

4. Container Management
docker stop <container_id>
docker start <container_id>
docker rm <container_id>
docker logs <container_id>
docker exec -it <container_id> bash
🔹 5. Dockerfile & Image Creation

Created a simple Flask application and containerized it.

📄 Dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "app.py"]
🔹 6. Build & Run Image
docker build -t myflaskapp .
docker run -d -p 5000:5000 myflaskapp

Access app:

http://localhost:5000
🔹 7. Docker Layer Caching
Each Dockerfile instruction creates a layer
Layers are cached for faster builds
Changing code only rebuilds necessary layers
🔹 8. Bind Mounts (Development)

Used bind mounts for live code updates without rebuilding image.

docker run -d -p 5000:5000 -v ${PWD}:/app myflaskapp

✔️ Enables:

Live code editing
Faster development workflow