FROM node:20-alpine AS builder
WORKDIR /app
COPY pmp_website/frontend/package*.json ./
RUN npm install
COPY pmp_website/frontend/ ./
ARG VITE_AUTH_API_BASE_URL=http://localhost:8000
ARG VITE_PMP_API_BASE_URL=http://localhost:8001
ENV VITE_AUTH_API_BASE_URL=$VITE_AUTH_API_BASE_URL
ENV VITE_PMP_API_BASE_URL=$VITE_PMP_API_BASE_URL
RUN npm run build

FROM nginx:1.27-alpine
COPY --from=builder /app/dist/ /usr/share/nginx/html/
EXPOSE 80
