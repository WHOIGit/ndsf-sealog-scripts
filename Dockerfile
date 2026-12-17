FROM python:3.14

# Uncomment this section to install our CA certificate to the container, and use
#   --build-arg http_proxy=http://199.92.162.241:3128 \
#   --build-arg https_proxy=http://199.92.162.241:3128
#RUN wget -O /usr/local/share/ca-certificates/squid-ca-cert.crt \
#        http://199.92.162.241/squid-ca-cert.crt \
# && update-ca-certificates

# Use the CA bundle mounted from the host when using the ssl module.
ENV SSL_CERT_FILE=/etc/ssl/certs/ca-certificates.crt

# Disable buffering so that output appears in logs immediately
ENV PYTHONUNBUFFERED=1


WORKDIR /usr/src/app

COPY pyproject.toml README.md LICENSE sealog.py ./
RUN pip install --no-cache-dir .

COPY . .
