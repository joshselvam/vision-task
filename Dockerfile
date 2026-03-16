FROM alpine:latest

# Install python3, nginx, and SSL CA certificates
RUN apk add --no-cache python3 nginx ca-certificates

# Create app directory
WORKDIR /app

# Copy the python app
COPY app/server.py /app/server.py

# Copy nginx config
COPY docker/nginx.conf /etc/nginx/nginx.conf

# Expose HTTP port
EXPOSE 80

# Start both the python server and nginx
# We run python in the background and nginx in the foreground.
CMD ["/bin/sh", "-c", "python3 /app/server.py & nginx -g 'daemon off;'"]
