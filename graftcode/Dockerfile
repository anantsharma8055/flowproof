# Follows Graftcode's MCP quick start: a Node image with the Graftcode Gateway (gg) installed.
FROM node:24
RUN curl -fsSL grft.dev/get/gg | sh && dpkg -i gg.deb && rm gg.deb
WORKDIR /app
COPY package.json index.js data.json ./
EXPOSE 80
CMD ["gg", "./package.json"]
