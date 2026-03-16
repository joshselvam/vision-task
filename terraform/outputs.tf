output "container_name" {
  description = "Name of the Docker container that was created."
  value       = docker_container.chuck_norris_app.name
}

output "url" {
  description = "URL where the application is reachable."
  value       = "http://localhost:${var.host_port}"
}
