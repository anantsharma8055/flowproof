# Follows Graftcode's MCP quick start: a Node image with the Graftcode Gateway (gg) installed.
FROM node:24
# The installer downloads the gateway from GitHub; retry the whole step because a dropped connection fails the build.
RUN n=0; until (curl -fsSL grft.dev/get/gg | sh && dpkg -i gg.deb && rm gg.deb); do n=$((n+1)); [ $n -ge 5 ] && exit 1; echo "retry $n"; sleep 5; done
WORKDIR /app
COPY package.json index.js data.json ./
EXPOSE 80
CMD ["gg", "./package.json"]
