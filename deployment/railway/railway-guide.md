# Railway Cloud Deployment Guide for CineVerse

Railway is a cloud platform for deploying full-stack web applications with instant database provisioning.

## Deploying via Railway CLI

```bash
# 1. Install Railway CLI
npm i -g @railway/cli

# 2. Login to Railway
railway login

# 3. Initialize Project
railway init

# 4. Add PostgreSQL and Redis Plugin
railway add -d postgres
railway add -d redis

# 5. Up Service
railway up
```
