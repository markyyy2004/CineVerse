# AWS EC2 & ECS Production Deployment Guide for CineVerse

This guide outlines step-by-step instructions for deploying CineVerse on AWS infrastructure using Amazon ECS (Elastic Container Service) with Fargate or standalone AWS EC2 instances with Docker Compose.

---

## Option 1: Standalone AWS EC2 Deployment (Docker Compose)

### 1. Launch an EC2 Instance
- **AMI**: Ubuntu Server 22.04 LTS (HVM)
- **Instance Type**: `t3.medium` (2 vCPU, 4GB RAM recommended)
- **Security Group Rules**:
  - `HTTP` (Port 80) -> Anywhere `0.0.0.0/0`
  - `HTTPS` (Port 443) -> Anywhere `0.0.0.0/0`
  - `SSH` (Port 22) -> Your IP address

### 2. Connect and Install Docker & Docker Compose
```bash
ssh -i your-key.pem ubuntu@<ec2-public-ip>

# Update package index & install Docker
sudo apt-get update && sudo apt-get install -y docker.io docker-compose-v2 git
sudo usermod -aG docker ubuntu
newgrp docker
```

### 3. Clone Repository & Setup Environment
```bash
git clone https://github.com/your-username/CineVerse.git
cd CineVerse

cp docker/.env.example .env
nano .env  # Update POSTGRES_PASSWORD, SECRET_KEY, and domain settings
```

### 4. Launch Stack
```bash
docker compose -f docker/docker-compose.yml -f docker/docker-compose.prod.yml up -d --build
docker compose ps
```

---

## Option 2: AWS ECS Fargate Container Deployment

### 1. Push Images to AWS ECR (Elastic Container Registry)
```bash
aws ecr create-repository --repository-name cineverse-backend
aws ecr create-repository --repository-name cineverse-frontend

aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin <aws-account-id>.dkr.ecr.us-east-1.amazonaws.com

docker build -t cineverse-backend -f docker/backend.Dockerfile .
docker tag cineverse-backend:latest <aws-account-id>.dkr.ecr.us-east-1.amazonaws.com/cineverse-backend:latest
docker push <aws-account-id>.dkr.ecr.us-east-1.amazonaws.com/cineverse-backend:latest

docker build -t cineverse-frontend -f docker/frontend.Dockerfile .
docker tag cineverse-frontend:latest <aws-account-id>.dkr.ecr.us-east-1.amazonaws.com/cineverse-frontend:latest
docker push <aws-account-id>.dkr.ecr.us-east-1.amazonaws.com/cineverse-frontend:latest
```

### 2. Provision Amazon RDS PostgreSQL & ElastiCache Redis
- Launch an RDS PostgreSQL 15 instance.
- Launch an ElastiCache Redis cluster.
- Store database passwords and secret keys in **AWS Secrets Manager**.

### 3. Register ECS Task Definition & Service
Apply the task definition specified in `deployment/aws/dockerrun.aws.json`.
