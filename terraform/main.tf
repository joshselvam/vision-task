terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {
  # Uses environment variables (DOCKER_HOST etc.) or defaults to local socket
}

resource "docker_image" "chuck_norris_app" {
  name = "chuck-norris-app:latest"
  build {
    context    = ".."
    dockerfile = "Dockerfile"
  }
}

resource "docker_container" "chuck_norris_app" {
  name  = var.container_name
  image = docker_image.chuck_norris_app.latest

  ports {
    internal = 80
    external = var.host_port
  }

  restart = "unless-stopped"
}
