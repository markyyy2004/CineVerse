# ==========================================
# Stage 1: Build Frontend Assets
# ==========================================
FROM node:20-alpine AS builder

WORKDIR /app

COPY frontend/package.json frontend/package-lock.json* ./
RUN npm ci --prefer-offline --no-audit

COPY frontend/ ./
RUN npm run build || npx vite build

# ==========================================
# Stage 2: Serve Static Assets via Nginx
# ==========================================
FROM nginx:1.25-alpine AS production

# Copy custom nginx configuration for frontend SPA routing
COPY docker/nginx.conf /etc/nginx/nginx.conf

# Copy compiled static distribution files from builder stage
COPY --from=builder /app/dist /usr/share/nginx/html

EXPOSE 80 443

HEALTHCHECK --interval=20s --timeout=5s --start-period=5s --retries=3 \
    CMD wget --no-verbose --tries=1 --spider http://localhost/ || exit 1

CMD ["nginx", "-g", "daemon off;"]
