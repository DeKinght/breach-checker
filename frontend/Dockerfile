FROM node:24-alpine AS lint
RUN npm install -g htmlhint@1.9.2
WORKDIR /site
COPY index.html style.css script.js ./
RUN htmlhint index.html

FROM nginx:alpine
LABEL org.opencontainers.image.source="https://github.com/DeKinght/breach-checker"
LABEL maintainer="pawel.czarnecki@student.put.poznan.pl"
COPY --from=lint /site/ /usr/share/nginx/html/
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80