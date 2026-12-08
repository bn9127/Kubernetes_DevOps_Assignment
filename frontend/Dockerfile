FROM node:20-alpine

WORKDIR /app

COPY package.json .
RUN npm install --production

COPY . .

EXPOSE 3000

ENV PORT=3000
ENV BACKEND_URL=http://flask-backend-service:5000
CMD ["node", "server.js"]
