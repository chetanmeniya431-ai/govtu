---
title_en: Docker and Containerization
---

## What is it?
- The problem: "**But it works on my computer!**" — on another PC with different versions the app fails.
- **Container** = the app + **everything** it needs (libraries, settings) **in one box**. Like a ship's steel container: truck, train, ship — it fits everywhere the same way.
- **Docker** = the best-known tool to make and run containers (**2013**, Solomon Hykes; in the **Go** language).

## Rules
### 1. Container vs Virtual Machine (important)

| | **Virtual Machine** | **Container** |
|---|---|---|
| What is inside | A **full OS** (Guest OS) | Only the app + libraries |
| OS kernel | Each has its own | **Shared from the Host** |
| Weight | **GB** | **MB** |
| To start | **Minutes** | **Seconds** |
| Managed by | **Hypervisor** | **Container engine** (Docker) |
| Isolation | **Strong** | A little less |
| On one server | A few | **Many** |

<svg viewBox="0 0 330 150" width="330" height="150" role="img" aria-label="In virtual machines each has its own guest OS; containers share the host OS">
  <g stroke="#059669" fill="#d1fae5"><rect x="5" y="122" width="150" height="22"/><rect x="5" y="98" width="150" height="22"/><rect x="5" y="74" width="150" height="22"/><rect x="5" y="36" width="72" height="36"/><rect x="83" y="36" width="72" height="36"/><rect x="5" y="12" width="72" height="22"/><rect x="83" y="12" width="72" height="22"/></g>
  <g stroke="#059669" fill="#d1fae5"><rect x="175" y="122" width="150" height="22"/><rect x="175" y="98" width="150" height="22"/><rect x="175" y="74" width="150" height="22"/><rect x="175" y="50" width="46" height="22"/><rect x="227" y="50" width="46" height="22"/><rect x="279" y="50" width="46" height="22"/></g>
  <g font-size="10" fill="#065f46" text-anchor="middle"><text x="80" y="137">Hardware</text><text x="80" y="113">Host OS</text><text x="80" y="89">Hypervisor</text><text x="41" y="58">Guest OS</text><text x="119" y="58">Guest OS</text><text x="41" y="27">App A</text><text x="119" y="27">App B</text><text x="250" y="137">Hardware</text><text x="250" y="113">Host OS</text><text x="250" y="89">Docker Engine</text><text x="198" y="65">App A</text><text x="250" y="65">App B</text><text x="302" y="65">App C</text></g>
  <g font-size="11" fill="currentColor"><text x="200" y="30">Container (light)</text></g>
</svg>

### 2. Docker terms

| Term | Meaning | In cooking |
|---|---|---|
| **Dockerfile** | Instructions to build (text) | Recipe |
| **Image** | A ready, **unchangeable** (read-only) template | Frozen packet |
| **Container** | The **running form** of an image | The heated dish |
| **Registry** | A place to keep images — **Docker Hub** | Supermarket |
| **Volume** | **Data stays** even if the container is removed | Fridge |
| **Network** | Link between containers | |
| **Docker Compose** | **Many** containers from one YAML | The whole thali |

- An Image is made **in Layers**; an unchanged layer is reused (cache) → fast.

### 3. Dockerfile

```dockerfile
FROM php:8.3-apache  # base image
WORKDIR /var/www/html  # working folder
COPY . .  # put the code inside
RUN docker-php-ext-install pdo_mysql  # runs at build time
EXPOSE 80  # tells the port
CMD ["apache2-foreground"]  # runs when the container starts
```
- **RUN = at build time; CMD = at start** (can be changed); **ENTRYPOINT** = always runs.
- **Multi-stage build** = build in the first stage, only finished files in the last image → a **small and safe** image (`FROM node AS build` … `COPY --from=build`).

### 4. Commands

| Command | What it does |
|---|---|
| `docker build -t app .` | Dockerfile → image |
| `docker run -d -p 8080:80 app` | Run a container (**outside 8080 : inside 80**) |
| `docker ps` / `ps -a` | Running / all |
| `docker images` | List of images |
| `docker exec -it <id> bash` | Go inside |
| `docker logs`, `stop`, `rm`, `rmi` | Log, stop, remove container, remove image |
| `docker pull` / `push` | From / to the registry |
| `docker compose up -d` | Start all services |

### 5. How it works, and security
- Linux **Namespaces** (what one can **see** — isolation) + **cgroups** (how much CPU/memory one can **use** — limits).
- Standard: **OCI (Open Container Initiative)**. Others: **Podman** (no daemon), **containerd**.
- To manage many containers → **Kubernetes** (Orchestration).
- Security: small images (Alpine), **do not run as root**, image scan (Trivy), **no** passwords in the image.

## Tricks
- **Dockerfile → (build) → Image → (run) → Container.** Like Class and Object: **Image = Class, Container = Object**.
- `-p 8080:80` → "**outside : inside**".
- **Namespace = a wall, cgroup = a ration.**
- To keep data → **Volume** (otherwise it goes with the container).

## Examples
**Example 1:** Why does a container start faster than a VM? → no full OS boot; **Host kernel is shared**

**Example 2:** The MySQL container was removed and the data was lost. The mistake? → no **Volume** was used

**Example 3:** To start app + database + redis with one command. → **Docker Compose**

**Example 4:** How many containers can be made from one image? → **any number**
