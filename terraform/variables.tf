variable "container_name" {
  description = "Name for the Docker container."
  type        = string
  default     = "chuck-norris-app"
}

variable "host_port" {
  description = "Port on the host to bind the container's HTTP port to."
  type        = number
  default     = 8080
}
