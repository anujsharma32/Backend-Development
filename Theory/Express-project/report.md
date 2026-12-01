# Theory Experiment 13: Containerizing an Express.js Application with Docker

## 1. Aim
To study and implement Linux containerization for a Node.js and Express.js backend service by pulling an official Ubuntu base image, running an interactive container, configuring the Express API inside the container, and committing the container into a custom Docker image (`express-project:v1`).

## 2. Objectives
- To pull an official base image (`ubuntu:24.04`) from Docker Hub.
- To launch and inspect an interactive background container (`express-container`) using Docker CLI.
- To develop and run an Express.js v5 server (`app.js`) bound to `0.0.0.0:3000` inside a Docker container.
- To verify host-to-container port mapping via a web browser at `http://localhost:3000`.
- To snapshot the running container into a reusable custom Docker image (`express-project:v1`) using `docker commit`.

## 3. Requirements
- **Runtime**: Node.js with Express.js (`^5.3.0`) and `nodemon` (`^3.1.14`)
- **Container Engine**: Docker Desktop / Docker CLI
- **Base Image**: `ubuntu:24.04`
- **Tools**: Terminal / CLI, Web Browser

## 4. Theory
Docker packages applications and their runtime dependencies into isolated, portable containers:
1. **Base Images & Docker Hub**:
   Official images such as `ubuntu:24.04` provide a minimal Linux filesystem from which custom environments can be built.
2. **Containers vs Images**:
   An **Image** is a read-only template (`ubuntu:24.04`, `express-project:v1`), while a **Container** is a runnable instance (`express-container`) with a writable top layer.
3. **Network Binding (`0.0.0.0`)**:
   Binding Express to `127.0.0.1` inside a container restricts traffic to the container's loopback interface. Binding to `"0.0.0.0"` allows Docker's port forwarding (`-p 3000:3000`) to route host browser requests into the container.
4. **Creating Images with `docker commit`**:
   `docker commit` captures the writable filesystem changes made inside a running container and saves them as a new tagged image (`express-project:v1`), which can also be exported as a `.tar` archive (`express-project-v1.tar`).

## 5. Implementation
The experiment artifacts reside in `Theory/Express-project/`:
1. **Package Configuration ([package.json](file:///Users/anujsharma/Desktop/Backend/Backend-Development/Theory/Express-project/package.json))**:
   Configures `"express": "^5.3.0"`, `"nodemon": "^3.1.14"`, and `"start": "node app.js"`.
2. **Express Server ([app.js](file:///Users/anujsharma/Desktop/Backend/Backend-Development/Theory/Express-project/app.js))**:
   ```javascript
   const express = require("express");
   const app = express();

   const PORT = 3000;

   app.get("/", (req, res) => {
       res.send("Hello! Express is running inside Docker.");
   });

   app.get("/api/students", (req, res) => {
       res.json([
           { id: 1, name: "Rahul", course: "BCA" },
           { id: 2, name: "Amit", course: "MCA" }
       ]);
   });

   app.listen(PORT, "0.0.0.0", () => {
       console.log(`Server running on port ${PORT}`);
   });
   ```
3. **Screenshots (`Screenshots/`)**:
   - `Ubuntu_image_pulled.png`: Pulling `ubuntu:24.04` from Docker Hub.
   - `Ubuntu_container_running.png`: Launching `express-container` and listing it with `docker ps`.
   - `Express_running.png`: Browser verifying `"Hello! Express is running inside Docker."` at `localhost:3000`.
   - `Custom_image.png`: Running `docker commit express-container express-project:v1` and verifying the image in `docker images`.

## 6. Procedure
1. Pull the Ubuntu 24.04 base image:
   ```bash
   docker pull ubuntu:24.04
   ```
2. Start an interactive container named `express-container` and verify it is running:
   ```bash
   docker run -dit --name express-container ubuntu:24.04 bash
   docker ps
   ```
3. Install Node.js inside the container, copy `app.js` and `package.json`, install Express dependencies, and start the server listening on `0.0.0.0:3000` with port forwarding (`-p 3000:3000`).
4. Verify the live response at `http://localhost:3000` and `http://localhost:3000/api/students`.
5. Commit the container state into a custom image and export it:
   ```bash
   docker commit express-container express-project:v1
   docker images
   ```

## 7. Output and Results
Verified directly from the recorded screenshots:
- **Image Pull (`Screenshots/Ubuntu_image_pulled.png`)**: Successfully downloaded `docker.io/library/ubuntu:24.04` (`sha256:562111b88caa...`).
- **Running Container (`Screenshots/Ubuntu_container_running.png`)**: `docker ps` confirms container `7c0da26cbe9a` (`express-container`) running `ubuntu:24.04`.
- **Browser Output (`Screenshots/Express_running.png`)**: Visiting `localhost:3000` displays `Hello! Express is running inside Docker.`.
- **Custom Image (`Screenshots/Custom_image.png`)**: `docker commit` produces `express-project:v1` (`6eb94baf4776`, disk usage `1.59GB`, content size `363MB`).

## 8. Learning Outcomes
- Understood the difference between Docker images and running containers.
- Learned how to pull base images, launch detached interactive containers, and inspect them via `docker ps` and `docker images`.
- Understood why containerized web servers must bind to `0.0.0.0` rather than `127.0.0.1` to accept forwarded host traffic.
- Learned how `docker commit` creates a custom image snapshot from a configured container.

## 9. Conclusion
Theory Experiment 13 demonstrates the end-to-end Docker workflow of pulling a Linux base image, running an Express.js API inside a container, verifying it from the host browser, and saving the environment as a custom Docker image.

## 10. Viva Questions
**Q1: Why is `app.listen(PORT, "0.0.0.0")` required inside a Docker container?**  
**Ans:** Listening on `0.0.0.0` binds Express to all network interfaces inside the container, allowing Docker's port mapping (`-p 3000:3000`) to forward requests from the host machine.

**Q2: What does `docker commit express-container express-project:v1` do?**  
**Ans:** It captures the filesystem changes made inside the running `express-container` and creates a new reusable Docker image tagged `express-project:v1`.

**Q3: What is the difference between building an image with `docker commit` versus a `Dockerfile`?**  
**Ans:** `docker commit` snapshots a manually modified container, whereas a `Dockerfile` defines reproducible, version-controlled build instructions that create smaller, cleaner images.
