# DigitalOcean Deployment Guide for CineVerse

Deploy CineVerse on DigitalOcean using either **DigitalOcean App Platform** or a **DigitalOcean Droplet (Docker VPS)**.

## Option A: DigitalOcean App Platform
1. Log into your DigitalOcean Control Panel.
2. Go to **Apps** -> **Create App**.
3. Select **GitHub** and authorize access to `CineVerse`.
4. Import `deployment/digitalocean/app-spec.yaml`.
5. Click **Launch App**.

## Option B: DigitalOcean Droplet (Docker VPS)
1. Create a 2GB RAM / 1 vCPU Ubuntu 22.04 Droplet.
2. Clone repository and run `docker compose -f docker/docker-compose.yml up -d`.
