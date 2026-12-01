# Theory Experiment 15: Dockerizing Backend Microservices (Express.js & FastAPI)

## 1. Aim
To design and write production-oriented `Dockerfile` configurations for two backend microservices — a Node.js **Express.js** service and a Python **FastAPI** service — implementing an identical Student REST API contract.

## 2. Objectives
- To write an Alpine-based `Dockerfile` (`node:22-alpine`) for an Express.js REST API (`express-app`).
- To write a slim Python `Dockerfile` (`python:3.12-slim`) for a FastAPI + Uvicorn REST API (`fastapi-app`).
- To optimize Docker build caching by copying dependency manifests (`package*.json`, `requirements.txt`) prior to application source files.
- To expose an identical JSON API contract (`/`, `/health`, `/students`) across both Node.js and Python containers.

## 3. Requirements
- **Node.js Service (`express-app`)**: Node.js 22 (`node:22-alpine`), Express (`^4.21.2`)
- **Python Service (`fastapi-app`)**: Python 3.12 (`python:3.12-slim`), `fastapi`, `uvicorn`
- **Container Engine**: Docker CLI / Docker Desktop
- **Tools**: Visual Studio Code, Terminal / CLI, cURL

## 4. Theory
Declarative `Dockerfile` builds replace manual container configuration (`docker commit`) with reproducible, layered images:
1. **Lightweight Base Images**:
   - `node:22-alpine` uses Alpine Linux to minimize container footprint for Node.js services.
   - `python:3.12-slim` strips non-essential OS packages while keeping standard Debian glibc compatibility for Python wheels.
2. **Layer Caching Strategy**:
   Copying `package*.json` or `requirements.txt` and running `npm install --omit=dev` or `pip install --no-cache-dir -r requirements.txt` *before* copying `server.js` or `main.py` ensures dependency layers are cached whenever only application code changes.
3. **Production Flags & Host Binding**:
   - `--omit=dev` avoids shipping devDependencies into production containers.
   - `--no-cache-dir` prevents `pip` from bloating image size with cached archives.
   - Both servers bind to `0.0.0.0` (`port 3000` for Express, `port 8000` for Uvicorn) so container ports can be published to the host.

## 5. Implementation
The experiment artifacts reside in `Theory/Lecture39/`:

### A. Express.js Microservice (`express-app/`)
- **[express-app/Dockerfile](file:///Users/anujsharma/Desktop/Backend/Backend-Development/Theory/Lecture39/express-app/Dockerfile)**:
  ```dockerfile
  FROM node:22-alpine
  WORKDIR /app
  COPY package*.json ./
  RUN npm install --omit=dev
  COPY server.js .
  EXPOSE 3000
  CMD ["npm", "start"]
  ```
- **[express-app/server.js](file:///Users/anujsharma/Desktop/Backend/Backend-Development/Theory/Lecture39/express-app/server.js)**:
  Binds to `process.env.PORT || 3000` on `"0.0.0.0"` and exposes `GET /`, `GET /health`, and `GET /students`.

### B. FastAPI Microservice (`fastapi-app/`)
- **[fastapi-app/Dockerfile](file:///Users/anujsharma/Desktop/Backend/Backend-Development/Theory/Lecture39/fastapi-app/Dockerfile)**:
  ```dockerfile
  FROM python:3.12-slim
  WORKDIR /app
  COPY requirements.txt .
  RUN pip install --no-cache-dir -r requirements.txt
  COPY main.py .
  EXPOSE 8000
  CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
  ```
- **[fastapi-app/main.py](file:///Users/anujsharma/Desktop/Backend/Backend-Development/Theory/Lecture39/fastapi-app/main.py)**:
  Initializes `FastAPI(title="Student API")` and serves the matching `GET /`, `GET /health`, and `GET /students` routes.

## 6. Procedure
1. Build and run the Express container:
   ```bash
   cd Theory/Lecture39/express-app
   docker build -t student-api-express .
   docker run -d -p 3000:3000 --name express-student-api student-api-express
   curl http://localhost:3000/
   curl http://localhost:3000/health
   curl http://localhost:3000/students
   ```
2. Build and run the FastAPI container:
   ```bash
   cd ../fastapi-app
   docker build -t student-api-fastapi .
   docker run -d -p 8000:8000 --name fastapi-student-api student-api-fastapi
   curl http://localhost:8000/
   curl http://localhost:8000/health
   curl http://localhost:8000/students
   ```

## 7. Expected Results
Both containers expose consistent JSON responses on their respective ports:
- `GET /`:
  - Express (`:3000`): `{"application": "Student API", "framework": "Express", "status": "running"}`
  - FastAPI (`:8000`): `{"application": "Student API", "framework": "FastAPI", "status": "running"}`
- `GET /health`: `{"status": "healthy"}`
- `GET /students`:
  ```json
  [
    { "id": 1, "name": "Aarav", "course": "CSE" },
    { "id": 2, "name": "Diya", "course": "CSE" }
  ]
  ```

## 8. Learning Outcomes
- Learned how to write clean, layer-cached `Dockerfile` definitions for both Node.js and Python backends.
- Applied production image-minimization practices (`alpine`, `slim`, `--omit=dev`, `--no-cache-dir`).
- Demonstrated language-agnostic microservice parity by containerizing identical API contracts in Express.js and FastAPI.

## 9. Conclusion
Theory Experiment 15 illustrates how Docker standardizes the packaging and execution of heterogeneous backend stacks (Express.js and FastAPI) behind consistent health and resource endpoints.

## 10. Viva Questions
**Q1: Why do both Dockerfiles copy `package*.json` or `requirements.txt` before copying the application source code?**  
**Ans:** Docker caches each instruction as a layer. Installing dependencies before copying `server.js` or `main.py` allows Docker to reuse the cached dependency layer when only application code is edited.

**Q2: What is the purpose of `--omit=dev` in `npm install` and `--no-cache-dir` in `pip install`?**  
**Ans:** Both flags reduce the final Docker image size by excluding development-only packages (`--omit=dev`) and wheel/package download caches (`--no-cache-dir`).

**Q3: Why does the FastAPI container start Uvicorn with `--host 0.0.0.0`?**  
**Ans:** By default Uvicorn binds to `127.0.0.1`, which is unreachable from outside the container. Binding to `0.0.0.0` makes port `8000` accessible through Docker's `-p 8000:8000` mapping.
