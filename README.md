# Chuck Norris Joke App (IaC Demo)

This repository demonstrates a small web application that displays a Chuck Norris joke from the public API at https://api.chucknorris.io/. It includes an end-to-end deployment pipeline using **Docker**, **Terraform**, and **Ansible**.

## 📦 What’s Included

- **Python HTTP app** that fetches a Chuck Norris joke and renders a simple HTML page.
- **Dockerfile** built on **Alpine Linux**.
- **NGINX** configured as a reverse proxy to the Python app.
- **Terraform** configuration to build the Docker image and run the container using the Docker provider.
- **Ansible** playbook to deploy the image/container (targeting `localhost` by default).

## 🚀 Quick Start (Local)

### 1) Build the Docker image

```bash
cd d:/repos/vision-task
docker build -t chuck-norris-app .
```

### 2) Run the container

```bash
docker run --rm -p 8080:80 chuck-norris-app
```

Then open: http://localhost:8080

> **Note:** If port `8080` is already in use on your machine, use a different host port:
>
> ```bash
docker run --rm -p 8081:80 chuck-norris-app
```
>
> Then open: http://localhost:8081

---

## 🧱 Project Structure

- `app/` - Python application source.
- `Dockerfile` - Builds a container image based on Alpine that runs the app behind NGINX.
- `terraform/` - Terraform config to build and run the Docker container.
- `ansible/` - Ansible playbook to deploy the container using the Docker module.

## 🔧 Customization

- Change the app behavior: edit `app/server.py`.
- Adjust nginx proxy rules: edit `docker/nginx.conf`.
- Modify deployment settings: update `terraform/variables.tf` or `ansible/site.yml`.

---

## Notes

- No pre-built Docker image is used; the image is built locally from the provided `Dockerfile`.
- The application uses only Python standard library dependencies (no external Python packages).
