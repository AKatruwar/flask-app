terraform {
  required_providers {
    digitalocean = {
      source  = "digitalocean/digitalocean"
      version = "0.0.103"
    }
  }
}

provider "digitalocean" {
  token = var.do_token
}

resource "digitalocean_app" "flask_app" {
  spec {
    name   = "flask-task-tracker"
    region = "nyc"

    service {
      name               = "web"
      instance_count     = 1
      instance_size_slug = "apps-s-1vcpu-0.5gb"

      github {
        repo           = "AKatruwar/flask-app"
        branch         = "code-to-cloud/add-about-page"
        deploy_on_push = true
      }

      http_port = 8080

      health_check {
        http_path             = "/health"
        initial_delay_seconds = 10
      }
    }
  }
}

output "app_url" {
  value       = digitalocean_app.flask_app.live_url
  description = "Live URL of the deployed Flask app"
}
