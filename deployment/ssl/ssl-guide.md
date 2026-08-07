# HTTPS & SSL Setup Guide for CineVerse

Production deployments require TLS/SSL encryption. CineVerse utilizes **Let's Encrypt** with Certbot for automated SSL certification.

## Step 1: Point DNS Domain A Record
Set your domain's DNS `A Record` to point `cineverse.com` and `www.cineverse.com` to your server's public IP address.

## Step 2: Generate Free SSL Certificate
Execute the initialization script:
```bash
chmod +x deployment/ssl/certbot-init.sh
./deployment/ssl/certbot-init.sh cineverse.com admin@cineverse.com
```

## Step 3: Verify Auto-Renewal
Certbot automatically renews certificates nearing expiration:
```bash
sudo certbot renew --dry-run
```
