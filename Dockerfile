FROM odoo:17

USER root
RUN apt-get update && apt-get install -y \
    build-essential \
    python3-dev \
    libldap2-dev \
    libsasl2-dev \
    libssl-dev \
    poppler-utils \
    && rm -rf /var/lib/apt/lists/*

# Copiamos requirements y los instalamos
COPY ./config/requirements.txt /tmp/requirements.txt

# Importante: instalar como root en el sistema, sin cache
RUN pip3 install --no-cache-dir -r /tmp/requirements.txt \
    && pip3 install --no-cache-dir debugpy pysftp==0.2.9

# Copia de addons (opcional; puedes montar por volumen también)
# COPY ./enterprise-addons /mnt/extra-addons/enterprise-addons
RUN chown -R odoo:odoo /mnt/extra-addons

USER odoo

# en tu Dockerfile
CMD ["/usr/bin/odoo", "-c", "/etc/odoo/odoo.conf", "--dev", "xml"]

