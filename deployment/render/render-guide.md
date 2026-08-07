# Render Cloud Deployment Guide for CineVerse

Render provides zero-downtime automated deployments using Infrastructure as Code via `render.yaml` Blueprint files.

## Step 1: Connect Repository to Render
1. Log into your account at [Render.com](https://render.com).
2. Click **Blueprints** -> **New Blueprint Instance**.
3. Grant access to your GitHub repository `CineVerse`.

## Step 2: Configure Environment Secrets
Render will detect `render.yaml` and automatically spin up:
- Managed PostgreSQL Instance (`cineverse-postgres`)
- Managed Redis Cache (`cineverse-redis`)
- FastAPI Backend Service (`cineverse-backend`)
- React Frontend Service (`cineverse-frontend`)

## Step 3: Verification
Once built:
- Access Frontend at `https://cineverse-frontend.onrender.com`
- Access Backend API at `https://cineverse-backend.onrender.com/docs`
