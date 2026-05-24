## 🔹 9. Docker Volumes (Data Persistence)

Implemented a real-world use case using Docker volumes with a Flask application.

### 🎯 Objective
- Persist application data even after container deletion
- Simulate real-world scenarios like logs or database storage

---

### 🧩 Steps Performed

#### 1. Created Volume
```bash
docker volume create flaskdata
2. Ran Container with Volume
docker run -d -p 5000:5000 -v flaskdata:/data myflaskapp
3. Application Logic
Writes data to /data/output.txt
Reads stored data via API
4. Verified Persistence
Accessed:
http://localhost:5000

→ Writes data

Checked:
http://localhost:5000/read

→ Displays stored data

5. Deleted Container
docker rm -f <container_id>
6. Re-ran Container with Same Volume
docker run -d -p 5000:5000 -v flaskdata:/data myflaskapp
✅ Result
Data persisted successfully
Volume remained intact even after container removal
🧠 Key Learnings
Containers are ephemeral
Volumes provide persistent storage
Data lives outside container lifecycle
Essential for databases and production systems