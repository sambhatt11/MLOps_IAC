terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0.2"
    }
  }
}

provider "docker" {}

# Build the Docker image
resource "docker_image" "model_image" {
  name         = "model:latest"
  build {
    context    = "${path.module}"
    dockerfile = "${path.module}/Dockerfile"
  }
}

# Run the container
resource "docker_container" "model_container" {
  name  = "model_container"
  image = docker_image.model_image.image_id

  ports {
    internal = 8501
    external = 8501
  }
}
