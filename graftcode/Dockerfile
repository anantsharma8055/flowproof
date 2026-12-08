# Follows Graftcode's MCP quick start: a Node image with the Graftcode Gateway (gg) installed.
FROM node:24
# Prefer IPv4: IPv6 inside Docker Desktop can hang, and the installer's own curl calls cannot be told to use -4.
RUN echo 'precedence ::ffff:0:0/96 100' >> /etc/gai.conf
# The installer downloads the gateway from GitHub; retry the whole step because a dropped connection fails the build.
RUN n=0; until (curl -fsSL grft.dev/get/gg | sh && dpkg -i gg.deb && rm gg.deb); do n=$((n+1)); [ $n -ge 5 ] && exit 1; echo "retry $n"; sleep 3; done
WORKDIR /app
COPY package.json index.js data.json ./
EXPOSE 80
CMD ["gg", "./package.json"]
