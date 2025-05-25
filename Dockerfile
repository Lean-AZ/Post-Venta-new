# Dockerfile
FROM odoo:17

USER root

RUN apt-get update && apt-get install -y \
        build-essential \
        python3-dev \
        libldap2-dev \
        libsasl2-dev \
        libssl-dev \
    && rm -rf /var/lib/apt/lists/*

USER odoo

# now install both your requirements *and* debugpy
RUN pip3 install -r /etc/odoo/requirements.txt debugpy

COPY ./enterprise-addons /mnt/extra-addons/enterprise-addons

CMD ["python3", "-m", "debugpy", "--listen", "0.0.0.0:5680", "--wait-for-client", "/usr/bin/odoo", "-c", "/etc/odoo/odoo.conf", "--dev", "xml"]
