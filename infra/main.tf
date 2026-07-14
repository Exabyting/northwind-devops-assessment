# Reproducible environment for Northwind, defined as code.
#
# Uses the Docker provider so it applies locally with no cloud account or spend.
# It provisions the same app + database as a "UAT-like" environment.
#
# This configuration is incomplete and has issues to resolve (see the IaC task):
#   - a value is hardcoded that should not be
#   - a port is exposed more widely than it should be
#   - `terraform plan` currently fails because something it references isn't declared
#   - there are no outputs

terraform {
  required_version = ">= 1.5.0"
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {}

resource "docker_network" "northwind" {
  name = "northwind-uat"
}

resource "docker_image" "db" {
  name = "postgres:16"
}

resource "docker_container" "db" {
  name  = "northwind-uat-db"
  image = docker_image.db.image_id

  env = [
    "POSTGRES_USER=app",
    "POSTGRES_PASSWORD=app",
    "POSTGRES_DB=app",
  ]

  networks_advanced {
    name = docker_network.northwind.name
  }

  # Database published on every host interface.
  ports {
    internal = 5432
    external = 5432
    ip       = "0.0.0.0"
  }
}

resource "docker_image" "api" {
  name = "northwind-api:${var.app_version}"
  build {
    context = "${path.module}/../app"
  }
}

resource "docker_container" "api" {
  name  = "northwind-uat-api"
  image = docker_image.api.image_id

  env = [
    "DATABASE_URL=postgres://app:${var.db_password}@northwind-uat-db:5432/app",
    "API_KEY=sk-live-northwind-9f83a2c1baked",
    "APP_VERSION=${var.app_version}",
  ]

  networks_advanced {
    name = docker_network.northwind.name
  }

  ports {
    internal = 8000
    external = 18080
  }

  depends_on = [docker_container.db]
}
