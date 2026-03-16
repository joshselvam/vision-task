# Terraform Deployment (Docker)

This folder contains Terraform configuration that builds the Docker image from the project `Dockerfile` and runs it as a container.

## Prerequisites

- Terraform (>= 1.0)
- Docker (running locally)

## Quick Start

From the `terraform/` directory:

```bash
terraform init
terraform apply -auto-approve
```

After apply completes, open the URL printed in the outputs (default: http://localhost:8080).

## Customization

- Change the host port by setting `host_port` (e.g., `terraform apply -var "host_port=9090"`).
- Change the container name by setting `container_name`.
