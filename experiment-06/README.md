# Experiment 06 – Explore Docker Commands for Content Management

## Aim

To explore Docker commands used for content management — obtaining images, creating and running containers, viewing and controlling container state, accessing and copying content, and removing containers and images.

## Learning Objectives

By the end of this experiment, a student should be able to:

- Explain why Docker exists and what problem it solves compared to running an application directly on a machine.
- Explain what a Docker image and a Docker container are, and how they relate to each other.
- Explain how Docker Desktop on Windows with WSL2 provides Docker CLI access, and how that differs from a native Linux setup.
- Explain what "content management" means for a Docker image/container, in terms of the commands explored.
- Describe the purpose of each command explored: `docker --version`, `docker pull`, `docker images`, `docker run`, `docker ps`, `docker ps -a`, `docker exec`, `docker cp`, `docker inspect`, `docker logs`, `docker stop`, `docker start`, `docker rm`, `docker rmi`.
- Confirm that the `ubuntu:24.04` image was pulled and is present in the local image list after `docker pull`.

This experiment is scoped to Docker content-management commands only. Dockerfiles, Docker Compose, image publishing, orchestration, and in-depth networking/volumes are not part of this experiment.

## Requirements

- Windows with WSL2 enabled and Docker Desktop installed.
- A terminal with Docker CLI access (via WSL2).

**Install Docker Desktop (if not already installed):**

If Docker Desktop is not yet installed on your Windows machine, download and install it from the official Docker website: [https://www.docker.com/products/docker-desktop/](https://www.docker.com/products/docker-desktop/)

After installation:
1. Open Docker Desktop and sign in (or create a free Docker account).
2. In Docker Desktop **Settings**, go to **Resources → WSL integration** and enable integration with your WSL2 distribution (e.g., Ubuntu).
3. Click **Apply & Restart**.

Verify the installation from your WSL2 terminal:

```bash
docker --version
```

**Observe:** A version number is displayed, confirming the Docker CLI is accessible from within WSL2.

## Concept — Docker and Content Management

### Why Docker Exists

An application usually depends on a particular set of software, libraries, and configuration — a specific runtime version, particular system packages, specific environment variables. When an application is developed on one machine and then run on another (a teammate's machine, a test server, a production server), differences in that underlying setup can cause the application to behave differently or fail entirely, even though the application's own code hasn't changed. This is often summarized as "it works on my machine, but not on theirs."

**Docker** exists to address this problem. It lets an application be packaged together with the environment it needs — as a self-contained, isolated unit — so that it can run consistently regardless of what else is installed on the underlying machine.

### What Docker Is

Docker is a platform for building, running, and managing applications inside lightweight, isolated units. It has two parts a user interacts with:

- **Docker Engine** — the background service that actually creates and runs these isolated units on the machine.
- **Docker CLI** — the command-line tool (`docker ...`) used to instruct the Docker Engine — every command explored in this experiment is a Docker CLI command.

Two objects are central to this experiment:

- **Docker Image** — a read-only template containing an application (or, as in this experiment, a base operating system) and everything it needs to run. Images are typically obtained from a registry such as Docker Hub.
- **Docker Container** — a running (or stopped) instance created *from* an image. A container has its own writable layer on top of the image it came from, so changes made inside it don't alter the original image.

```text
Docker Image
      ↓
Docker Container
```

An image is the template; a container is what you get when that template is actually run.

### Environment Used for This Experiment

Docker can be used through more than one kind of setup, and this experiment's environment was one specific choice among them — not the only way Docker is used.

**Environment actually used in this experiment:**

```text
Windows
   ↓
WSL2
   ↕
Docker Desktop
   ↓
Docker Engine / Docker CLI
   ↓
Images / Containers
```

Here, Docker Desktop runs on Windows and uses WSL2 (Windows Subsystem for Linux) to provide the Linux environment Docker Engine needs. Docker CLI commands were run from a terminal, reaching the same Docker Engine underneath.

**Alternative: native Linux setup**, for contrast:

```text
Linux machine
      ↓
Docker Engine
      ↓
Docker CLI
      ↓
Images / Containers
```

A student working directly on a Linux machine would install Docker Engine natively, without needing WSL2 or Docker Desktop as an intermediate layer. Either way, the Docker CLI commands explored in this experiment — and what they mean for images and containers — are the same.

This experiment focuses on exploring content-management commands and assumes Docker is already available via Docker Desktop + WSL2.

### What "Content Management" Means in This Experiment

With images and containers established, "content management" refers to the set of operations used to obtain, run, inspect, move, and clean up that content:

| Concern | Role | Relevant command(s) |
|---|---|---|
| Obtaining an image | Downloading a template from a registry | `docker pull` |
| Viewing images | Seeing what image templates already exist locally | `docker images` |
| Creating/running a container | Turning an image into a live instance | `docker run` |
| Viewing container state | Seeing which containers are running or stopped | `docker ps`, `docker ps -a` |
| Accessing a running container | Running commands directly inside a live container | `docker exec` |
| Copying content | Moving files between the host machine and a container | `docker cp` |
| Inspecting Docker objects | Viewing detailed configuration/metadata of an image or container | `docker inspect` |
| Viewing container logs | Reviewing a container's process output | `docker logs` |
| Stopping/starting containers | Controlling a container's running state without removing it | `docker stop`, `docker start` |
| Removing containers | Deleting a container that is no longer needed | `docker rm` |
| Removing images | Deleting an image that is no longer needed | `docker rmi` |

The practical procedure below walks through these commands in sequence, beginning with a CLI version check (`docker --version`).

## Procedure

### Step 1 — Check the Docker Version

**What:** Confirm the Docker CLI is available and check its version.

**Why:** A baseline check before running any other Docker command.

```bash
docker --version
```

**Observe:** A version number is displayed, confirming the Docker CLI is working.

### Step 2 — View the Existing Local Images

**What:** List the images already present locally, before pulling anything new.

**Why:** Shows what images are already stored locally. After Step 4 (`docker pull`), `ubuntu:24.04` will appear in this list.

```bash
docker images
```

**Observe:** Note the number of images currently listed. Your count will depend on what has been pulled previously on your machine.

### Step 3 — View the Existing Containers

**What:** List all containers, both running and stopped.

**Why:** `docker ps` alone only shows running containers; `docker ps -a` is needed to see the full picture, including stopped ones.

```bash
docker ps
docker ps -a
```

**Observe:** `docker ps` lists only running containers. `docker ps -a` lists all containers including stopped ones. These two commands together show the full container state.

### Step 4 — Pull the Ubuntu 24.04 Image

**What:** Download the Ubuntu 24.04 image from Docker Hub.

**Why:** This demonstrates `docker pull` — the command used to obtain a Docker image from a registry.

```bash
docker pull ubuntu:24.04
```

**Observe:** The pull completes successfully. Docker reports download progress for each image layer (compressed transfer size and decompressed local size). The resulting local image shows:

```text
Repository: ubuntu
Tag:        24.04
Image ID:   <image-id>
```

The image ID is specific to the version pulled on your machine and date.

### Step 5 — Confirm the Pulled Image Locally

**What:** List local images again to confirm the pull.

**Why:** Verifies the new image is now stored locally.

```bash
docker images
```

**Observe:** The `ubuntu:24.04` image now appears in the local image list. Confirm the repository is `ubuntu` and the tag is `24.04`.

### Step 6 — `docker run`

**What:** `docker run` creates and starts a new container from a local image.

**Why:** This is how an image (a static template) becomes a container (a live instance).

```bash
docker run -it --name ubuntu-demo ubuntu:24.04 bash
```

This creates a container named `ubuntu-demo` and drops you into an interactive bash shell inside it. Type `exit` to leave the container and return to the host shell.

**Observe:** After typing `exit`, bash — the container's main process — exits, which causes the container to stop. `docker ps` no longer lists `ubuntu-demo`; `docker ps -a` shows it in the Exited state.

### Step 7 — `docker exec`

**What:** `docker exec` runs a command inside an already-running container, most commonly to open a shell into it.

**Why:** This is how content *inside* a running container is accessed directly, without stopping or restarting it.

When you typed `exit` in Step 6, bash — the container's main process — exited, which caused the container to stop. Before `docker exec` can attach to it, the container must be running again:

```bash
docker start ubuntu-demo
docker exec -it ubuntu-demo bash
```

**Observe:** `docker start` brings `ubuntu-demo` back to running state. `docker exec` then opens a new shell session inside it. Commands run here execute inside the container's isolated environment. Type `exit` to return to the host shell — the container keeps running this time because `bash` launched by `docker exec` is not the container's main process.

### Step 8 — `docker cp`

**What:** `docker cp` copies files or directories between the host machine and a container's filesystem, in either direction.

**Why:** This is the main mechanism for moving content in or out of a container without going through the container's own running processes.

From the `experiment-06/` directory (where `content.txt` is located):

```bash
# Copy content.txt from the host into the running container
docker cp content.txt ubuntu-demo:/tmp/content.txt

# Verify it arrived inside the container
docker exec ubuntu-demo cat /tmp/content.txt

# Copy it back out again
docker cp ubuntu-demo:/tmp/content.txt ./content_from_container.txt
```

A sample `content.txt` file is available in `experiment-06/` of the repository to use for this step.

**Observe:** The file is visible inside the container via `docker exec … cat`, and the copied-back file appears in the current directory on the host.

### Step 9 — `docker inspect`

**What:** `docker inspect` returns detailed, low-level metadata about an image or container — configuration, filesystem layers, network settings, and more.

**Why:** This is the command used to look inside an image's or container's configuration, beyond what `docker images`/`docker ps` summarize.

```bash
docker inspect ubuntu-demo
docker inspect ubuntu:24.04
```

**Observe:** A JSON document is printed for each target, showing detailed configuration and metadata — network settings, filesystem layers, environment variables, and more.

### Step 10 — `docker logs`

**What:** `docker logs` displays the output a container's main process has produced.

**Why:** This is how a container's activity is reviewed without needing to `exec` into it.

```bash
docker logs ubuntu-demo
```

**Observe:** Any output the container process wrote to stdout/stderr is shown here.

### Step 11 — `docker stop` / `docker start`

**What:** `docker stop` halts a running container; `docker start` restarts a stopped one without recreating it.

**Why:** These commands control a container's running state, distinct from creating (`docker run`) or removing (`docker rm`) it.

```bash
docker stop ubuntu-demo
docker ps
docker start ubuntu-demo
docker ps
```

**Observe:** After `docker stop`, the container disappears from `docker ps` (running only) but still appears in `docker ps -a` (all). After `docker start`, it returns to the running list.

### Step 12 — `docker rm` / `docker rmi`

**What:** `docker rm` removes a stopped container; `docker rmi` removes an image.

**Why:** These are the cleanup commands. A running container must be stopped before it can be removed, and an image still in use by a container cannot be removed until that container is gone.

```bash
docker stop ubuntu-demo
docker rm ubuntu-demo
docker rmi ubuntu:24.04
```

**Observe:** After `docker rm`, the container no longer appears in `docker ps -a`. After `docker rmi`, `ubuntu:24.04` no longer appears in `docker images`.

## Observation / Verification

| Check | Where | Confirms |
|---|---|---|
| Docker CLI available | `docker --version` | Docker version is displayed |
| Ubuntu image pulled | `docker pull ubuntu:24.04` | Download completes; progress reported per layer |
| Pulled image present locally | `docker images` | `ubuntu`, tag `24.04` appears in the image list |
| Container created and running | `docker ps` after Step 6 | `ubuntu-demo` listed as a running container |
| Host↔container content transfer | `docker cp` (Step 8) | File copied into and retrieved from `ubuntu-demo` |
| Container stopped and removed | `docker ps -a` after Step 12 | `ubuntu-demo` no longer listed |
| Image removed | `docker images` after Step 12 | `ubuntu:24.04` no longer listed |

## Common Mistakes

| Mistake | Symptom | Fix |
|---|---|---|
| Using `docker ps` alone to check for containers | Stopped containers appear to not exist | Use `docker ps -a` to include stopped containers |
| Confusing `docker images` with `docker ps` | Looking for a container in the image list, or vice versa | Images are templates (`docker images`); containers are running/stopped instances (`docker ps`/`docker ps -a`) |
| Trying to `docker rm` a running container | "container is running" error | Stop it first with `docker stop`, then `docker rm` |
| Trying to `docker rmi` an image still in use | "image is being used by a container" error | Remove the dependent container first, then remove the image |

## Quick Reference

| Command / Action | Purpose |
|---|---|
| `docker --version` | Check the installed Docker CLI version |
| `docker pull <image>` | Download an image from a registry |
| `docker images` | List locally stored images |
| `docker run <image>` | Create and start a container from an image |
| `docker ps` | List running containers |
| `docker ps -a` | List all containers, including stopped ones |
| `docker exec -it <container> <cmd>` | Run a command inside a running container |
| `docker cp <src> <dest>` | Copy content between host and container |
| `docker inspect <target>` | View detailed metadata about an image or container |
| `docker logs <container>` | View a container's output |
| `docker stop <container>` | Stop a running container |
| `docker start <container>` | Start a stopped container |
| `docker rm <container>` | Remove a container |
| `docker rmi <image>` | Remove an image |

## Result

The Ubuntu 24.04 image was pulled from Docker Hub with `docker pull ubuntu:24.04` and confirmed present in the local image list via `docker images`. A container named `ubuntu-demo` was created and started with `docker run -it --name ubuntu-demo ubuntu:24.04 bash`. The remaining content-management commands were applied to it: `docker exec` to open a shell inside the running container, `docker cp` to copy files between the host and the container, `docker inspect` to view its metadata, `docker logs` to review its output, `docker stop`/`docker start` to control its running state, and `docker rm`/`docker rmi` to remove the container and image. Each command was confirmed working against the `ubuntu-demo` container, demonstrating Docker's full content-management workflow.
