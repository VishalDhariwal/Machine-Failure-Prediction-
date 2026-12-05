# STAGE 1: Build React application
FROM node:22-alpine AS builder

WORKDIR /app

# Copy package files and install dependencies (cached layer)
COPY package*.json ./
RUN npm install

# Copy source code and build production bundle (outputs to /app/build)
COPY . .
ARG REACT_APP_API_URL=http://localhost:8000
ENV REACT_APP_API_URL=$REACT_APP_API_URL
RUN npm run build


# STAGE 2: Serve static files using Nginx
FROM nginx:alpine

# Remove default Nginx static files
RUN rm -rf /usr/share/nginx/html/*

# Copy React build output from Stage 1
COPY --from=builder /app/build /usr/share/nginx/html

# Expose Nginx port
EXPOSE 80

# Start Nginx in foreground
CMD ["nginx", "-g", "daemon off;"]