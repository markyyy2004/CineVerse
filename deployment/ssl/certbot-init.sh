#!/usr/bin/env bash
# Let's Encrypt Certbot SSL Initialization Script for CineVerse

set -eo pipefail

DOMAIN="${1:-cineverse.com}"
EMAIL="${2:-admin@cineverse.com}"

echo "Requesting Let's Encrypt SSL certificate for ${DOMAIN}..."

sudo apt-get update && sudo apt-get install -y certbot python3-certbot-nginx

sudo certbot --nginx -d "${DOMAIN}" -d "www.${DOMAIN}" \
    --non-interactive \
    --agree-tos \
    --email "${EMAIL}" \
    --redirect

echo "Configuring automatic SSL renewal cron job..."
(crontab -l 2>/dev/null; echo "0 12 * * * /usr/bin/certbot renew --quiet") | crontab -

echo "SSL Certificate installation completed successfully for ${DOMAIN}!"
