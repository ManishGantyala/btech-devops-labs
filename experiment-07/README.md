# Experiment 07 – Build and Run a Flask Application Using a Dockerfile, Then Create a New Image Version After Modifying the Application

## Aim

To containerize the Flask event registration application from Experiment 01 using a Dockerfile, build and run it as a Docker image/container, then modify the application and build a new image version to reflect that change.

## Learning Objectives

By the end of this experiment, a student should be able to:

- Explain what a Dockerfile is and how it turns a Flask application and its dependencies into a Docker image.
- Explain why `host='0.0.0.0'` is required when running Flask inside a container.
- Build a Docker image from a Dockerfile and run a container from it.
- Submit a registration form through a Flask container and confirm the response.
- Explain why an already-built image does not automatically reflect a later source change.
- Build a new, separately tagged image version after modifying the application, and run it as a new container.
- Verify two different versions of the same application running simultaneously from two different containers on different host ports.

This experiment follows Experiment 06 (Docker content-management commands) and applies those ideas to containerizing a real Flask application. The containerized image produced here is the starting point for Experiment 08 (Kubernetes).

## Requirements

- Docker (as set up and explored in Experiment 06 — Docker Desktop with WSL2).
- The Flask application source files in this experiment's directory (`app.py`, `requirements.txt`, `templates/`, `static/`) and a `Dockerfile`.
- A web browser, to verify the running application.

## Concept

### Why a Dockerfile Is Needed

In Experiment 01, running the Flask application required manually creating a virtual environment, installing Flask, and running `python app.py`. A Dockerfile captures those steps as instructions that Docker executes automatically, producing a self-contained image that runs identically on any machine — without needing Python, a virtual environment, or any manual setup on the host.

### What This Experiment's Dockerfile Does

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .
COPY templates/ ./templates/
COPY static/ ./static/

EXPOSE 5000

CMD ["python", "app.py"]
```

| Instruction | What it does |
|---|---|
| `FROM python:3.11-slim` | Starts from a minimal official Python 3.11 image — provides Python without extra packages |
| `WORKDIR /app` | Sets `/app` as the working directory inside the image for all following instructions |
| `COPY requirements.txt .` | Copies `requirements.txt` from the build context into `/app` |
| `RUN pip install --no-cache-dir -r requirements.txt` | Installs Flask into the image at build time |
| `COPY app.py .` | Copies the Flask application file into `/app` |
| `COPY templates/ ./templates/` | Copies the HTML template directory into `/app/templates/` |
| `COPY static/ ./static/` | Copies the static files (CSS, JavaScript) into `/app/static/` |
| `EXPOSE 5000` | Documents that Flask listens on port 5000 inside the container |
| `CMD ["python", "app.py"]` | Runs `python app.py` when the container starts, which initialises the database and starts Flask |

### Why `COPY requirements.txt` Comes Before `COPY app.py`

Docker builds images one layer at a time and caches each layer. Because `requirements.txt` changes rarely while `app.py` and templates change more often, placing the `COPY requirements.txt` / `RUN pip install` instructions before the application `COPY` instructions means the dependency installation layer is reused from cache on most rebuilds. Only when `requirements.txt` itself changes does Docker re-run `pip install`. This is a standard Dockerfile optimisation.

### Why `host='0.0.0.0'` Is Required Inside a Container

By default, `app.run()` binds Flask to `127.0.0.1` — the loopback interface. Inside a container, `127.0.0.1` refers to the container's own loopback; the host machine cannot reach it, regardless of the `-p` port mapping used in `docker run`. Setting `host='0.0.0.0'` tells Flask to accept connections on all network interfaces, including the one Docker connects to the host. Without this, Flask starts but the application is unreachable from the browser.

This change is made only in `experiment-07/app.py`. The `experiment-01/app.py` is not modified — `experiment-07/app.py` is a separate copy prepared for container use.

### SQLite Inside a Container

Flask writes `registrations.db` to its working directory (`/app/`) inside the container. Data stored this way lives in the container's writable layer — it is accessible for the container's lifetime and is lost when the container is removed with `docker rm`. This is expected behaviour for this experiment. Docker volumes handle data persistence across container restarts, but they are not part of this experiment's scope.

### From Image to Container, and Image Versioning

An **image** is a fixed snapshot produced by `docker build`. A **container** is a running instance created from an image by `docker run`. Modifying source files after a build does not change the image or any running container — a new `docker build` is required. This experiment demonstrates that directly:

1. Build `techfest-app:v1`, run it, verify it.
2. Modify the application source.
3. Build `techfest-app:v2`, run it on a separate host port, verify the change.

Both image versions coexist locally with distinct tags, making the before/after comparison direct and simultaneous.

### Overall Flow

**Initial build and run:**

```text
Flask application source
        ↓
Dockerfile
        ↓
docker build
        ↓
techfest-app:v1
        ↓
docker run
        ↓
techfest-container (host port 5001 → container port 5000)
        ↓
Flask application reachable at http://localhost:5001
```

**After modifying the application:**

```text
Modify templates/index.html
        ↓
docker build
        ↓
techfest-app:v2
        ↓
docker run
        ↓
techfest-container-v2 (host port 5002 → container port 5000)
        ↓
Updated Flask application reachable at http://localhost:5002
```

## Project Structure

```text
experiment-07/
├── Dockerfile
├── app.py
├── requirements.txt
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

All files must be present in `experiment-07/` before running `docker build` — they form the build context that Docker reads.

## Procedure

### Step 1 — Confirm the Application Files and Dockerfile

**What:** Verify the experiment directory contains the Flask application and the Dockerfile.

**Why:** `docker build` needs the Dockerfile and all files it references (via `COPY`) present together in the build context directory.

**Command:**

```bash
ls experiment-07/
ls experiment-07/templates/
ls experiment-07/static/
```

**Observe:** `experiment-07/` contains `Dockerfile`, `app.py`, `requirements.txt`, `templates/`, and `static/`. `templates/` contains `index.html`; `static/` contains `style.css` and `script.js`.

### Step 2 — Build `techfest-app:v1`

**What:** Build the first Docker image from the Dockerfile.

**Why:** This installs Flask and packages the entire Flask application source into a single image, tagged `v1`.

**Command:** Run from the `experiment-07/` directory:

```bash
docker build -t techfest-app:v1 .
```

**Observe:** The build output shows each layer completing in order. The `pip install` step downloads Flask. The build ends with:

```text
Successfully built <image-id>
Successfully tagged techfest-app:v1
```

`techfest-app:v1` appears in `docker images`.

### Step 3 — Run `techfest-container` from `techfest-app:v1`

**What:** Start a container from `techfest-app:v1`, mapping host port 5001 to the container's Flask port 5000.

**Why:** The image is a static template; running it creates a live container with Flask started inside it. Port 5001 on the host is mapped to port 5000 inside the container — this is the path a browser request takes to reach Flask.

**Command:**

```bash
docker run -d --name techfest-container -p 5001:5000 techfest-app:v1
```

| Flag | Meaning |
|---|---|
| `-d` | Detached — runs the container in the background |
| `--name techfest-container` | Assigns a fixed name for use in later commands |
| `-p 5001:5000` | Maps host port 5001 to container port 5000 (where Flask is listening) |

**Observe:** `docker ps` lists `techfest-container` as running.

### Step 4 — Verify the Flask Application (v1)

**What:** Open the registration form in a browser through the running container.

**Why:** Confirms the image build and container startup produced a working Flask application, not just a container that exists.

**Action:** Open `http://localhost:5001` in a browser.

**Observe:** The TechFest 2026 Event Registration form loads with the heading **"TechFest 2026 - Event Registration"**. Submit a test registration — the page should reload and display the green "Registration successful!" message, confirming Flask is receiving and handling form submissions inside the container.

### Step 5 — Modify the Application

**What:** Change the page heading in `experiment-07/templates/index.html`.

**Why:** This is the source change that `techfest-app:v2` will capture. The running `techfest-container` (from `v1`) will not pick up this change automatically — the image must be rebuilt.

**Action:** Open `experiment-07/templates/index.html` and find:

```html
<h1>TechFest 2026 - Event Registration</h1>
```

Change it to:

```html
<h1>TechFest 2026 - Docker Containerized Application</h1>
```

Save the file.

**Observe:** The change is made only on disk. Reload `http://localhost:5001` — `techfest-container` still shows the old heading, confirming that a running container does not re-read source files. A new image build is needed.

### Step 6 — Build `techfest-app:v2`

**What:** Build a new image from the same Dockerfile, now reading the modified application files, tagged `v2`.

**Why:** `docker build` re-reads all source files from disk at build time. The modified `templates/index.html` is picked up; the resulting image is a new snapshot containing the change.

**Command:** Run from the `experiment-07/` directory:

```bash
docker build -t techfest-app:v2 .
```

**Observe:** `techfest-app:v2` appears in `docker images` alongside `techfest-app:v1`. The `pip install` layer is served from Docker's build cache — `requirements.txt` did not change, so this step completes faster than in the first build.

### Step 7 — Run `techfest-container-v2` from `techfest-app:v2`

**What:** Start a new container from `techfest-app:v2`, on host port 5002.

**Why:** A new container is required to run the new image. Port 5002 lets it run alongside `techfest-container` (port 5001) without a port conflict.

**Action:** Confirm port 5002 is free (`sudo lsof -i :5002`), then run:

```bash
docker run -d --name techfest-container-v2 -p 5002:5000 techfest-app:v2
```

**Observe:** `docker ps` lists both `techfest-container` and `techfest-container-v2` running simultaneously.

### Step 8 — Verify the Updated Application (v2)

**What:** Confirm `techfest-container-v2` on port 5002 serves the modified heading, and `techfest-container` on port 5001 is unchanged.

**Why:** This is the final evidence that each image version is an independent snapshot and that source changes only take effect after a new build.

**Action:** Open both addresses in a browser:

- `http://localhost:5001` — v1 container
- `http://localhost:5002` — v2 container

**Observe:**

- Port 5002: heading reads **"TechFest 2026 - Docker Containerized Application"** — the modification is present.
- Port 5001: heading still reads **"TechFest 2026 - Event Registration"** — the v1 container is unchanged.

Submit a registration on port 5002 to confirm Flask is fully operational in the v2 container.

![v2 application at http://localhost:5002 showing the updated heading](Screenshots/Docker%20v2.png)

## Observation / Verification

| Check | Where | Confirms |
|---|---|---|
| `techfest-app:v1` exists | `docker images` | The first image was built successfully |
| `techfest-container` runs | `docker ps` | A container was started from `techfest-app:v1` |
| Form loads and registration succeeds (v1) | Browser at `http://localhost:5001` | Flask handles requests inside the v1 container |
| Running v1 container does not reflect the modified heading | Browser at `http://localhost:5001` after Step 5 | An existing image/container does not automatically pick up source changes |
| `techfest-app:v2` exists | `docker images` | A second image was built from the modified source |
| `techfest-container-v2` runs | `docker ps` | A new container was started from `techfest-app:v2` |
| Port 5002 shows "Docker Containerized Application" | Browser at `http://localhost:5002` | v2 container serves the updated application |
| Port 5001 still shows "Event Registration" | Browser at `http://localhost:5001` | v1 container is unaffected by the source change or v2 build |

![Terminal showing both image versions in docker images and docker logs output from both containers](Screenshots/Terminal%20Output.png)

## Common Mistakes

| Mistake | Symptom | Fix |
|---|---|---|
| `app.run()` without `host='0.0.0.0'` | Container starts and runs, but browser cannot reach the application on the mapped port | Confirm `app.py` uses `app.run(host='0.0.0.0', ...)` and rebuild |
| Running `docker build` from the wrong directory | `COPY` instructions fail — "file not found" | Run `docker build` from the `experiment-07/` directory; the `.` at the end refers to the current directory as the build context |
| Expecting `techfest-container` to show the modified heading | Port 5001 still shows the old heading after editing the source | A running container does not re-read source files; build `techfest-app:v2` and run a new container |
| Rebuilding without changing the tag | The old version is silently overwritten; v1 and v2 cannot be compared | Use a new tag for each build (`v1`, `v2`) |
| Port 5001 or 5002 already in use | `docker run` fails with "port is already allocated" | Check with `sudo lsof -i :5001` and `sudo lsof -i :5002`; stop the conflicting process first |
| Container name already in use | `docker run` fails with "Conflict. The container name … is already in use" | A stopped container with the same name still occupies the name. Remove it first with `docker rm <container-name>`, then re-run |
| Expecting SQLite data to persist after `docker rm` | Registrations disappear when the container is removed | SQLite data lives in the container's writable layer and is lost on removal. Docker volumes address this — not covered in this experiment |

## Quick Reference

| Command | Purpose |
|---|---|
| `docker build -t techfest-app:v1 .` | Build the first image version from the Dockerfile |
| `docker run -d --name techfest-container -p 5001:5000 techfest-app:v1` | Run the v1 container; host port 5001 maps to Flask port 5000 |
| `docker build -t techfest-app:v2 .` | Build a new image version after modifying the application |
| `docker run -d --name techfest-container-v2 -p 5002:5000 techfest-app:v2` | Run the v2 container; host port 5002 maps to Flask port 5000 |
| `docker images` | Confirm both `techfest-app:v1` and `techfest-app:v2` exist locally |
| `docker ps` | Confirm both containers are running |
| `http://localhost:5001` | Access the v1 container |
| `http://localhost:5002` | Access the v2 container |

## Result

The Flask event registration application from Experiment 01 was containerized using a Dockerfile based on `python:3.11-slim`. The Dockerfile installs Flask from `requirements.txt`, copies the application source (`app.py`, `templates/`, `static/`), exposes port 5000, and starts the application with `python app.py`. A first image, `techfest-app:v1`, was built and run as `techfest-container` on host port 5001; the registration form and submission were verified working through Flask inside the container. The application was then modified — the page heading was changed to "TechFest 2026 - Docker Containerized Application" — and a new image, `techfest-app:v2`, was built from the updated source. A second container, `techfest-container-v2`, was run from the v2 image on host port 5002 and verified as serving the updated application, while `techfest-container` on port 5001 continued serving the original heading, demonstrating that each image is an independent snapshot and that source changes require a new build to take effect.
