# Docker Compose Setup for Odoo 17

This Docker Compose setup is designed to create a development environment for Odoo 15 with a PostgreSQL database.

## First Step: Create Docker Network

Before running the Docker Compose file, create the external network `my-network-17`:

```bash
docker network create my-network-17
```
## Usage
docker exec odoo-docker-17-web-1 odoo -d prueba3 -u ghr_compliance --stop-after-init

Starting the Services run: 
```bash
docker compose build --no-cache
cd odoo-docker-17

docker logs -f odoo-docker-17-web-1

```docker
to start the services in detached mode.
Accessing Odoo: Access Odoo at http://localhost:8069.

Stopping the Services: 
```bash
Use docker-compose down
```
to stop the services.

# Odoo Module Scaffolding Script

A Python script to scaffold a basic folder structure for an Odoo module.

Usage
Run the script with the desired module name as an argument:

```bashID
Requerimiento
Descripción
Prioridad
Estado
R-10
Invitaciones por Correo Electrónico
Funcionalidad para enviar el formulario a los usuarios a través de una invitación por correo electrónico.
Alta
Pendiente
R-11
Notificación Automática al Usuario
Envío automático del imprimible de respuestas al correo del usuario que completó la información.
Alta
Pendiente
R-12
Compilación de Documentos Faltantes
Recopilación automática de los documentos no adjuntados o pendientes, estructurada para ser enviada fácilmente por correo electrónico.
Alta
Pendiente


ID
Requerimiento
Descripción
Prioridad
Estado
R-10
Invitaciones por Correo Electrónico
Funcionalidad para enviar el formulario a los usuarios a través de una invitación por correo electrónico.
Alta
Pendiente
R-11
Notificación Automática al Usuario
Envío automático del imprimible de respuestas al correo del usuario que completó la información.
Alta
Pendiente
R-12
Compilación de Documentos Faltantes
Recopilación automática de los documentos no adjuntados o pendientes, estructurada para ser enviada fácilmente por correo electrónico.
Alta
Pendiente


ID
Requerimiento
Descripción
Prioridad
Estado
R-10
Invitaciones por Correo Electrónico
Funcionalidad para enviar el formulario a los usuarios a través de una invitación por correo electrónico.
Alta
Pendiente
R-11
Notificación Automática al Usuario
Envío automático del imprimible de respuestas al correo del usuario que completó la información.
Alta
Pendiente
R-12
Compilación de Documentos Faltantes
Recopilación automática de los documentos no adjuntados o pendientes, estructurada para ser enviada fácilmente por correo electrónico.
Alta
Pendiente


ID
Requerimiento
Descripción
Prioridad
Estado
R-10
Invitaciones por Correo Electrónico
Funcionalidad para enviar el formulario a los usuarios a través de una invitación por correo electrónico.
Alta
Pendiente
R-11
Notificación Automática al Usuario
Envío automático del imprimible de respuestas al correo del usuario que completó la información.
Alta
Pendiente
R-12
Compilación de Documentos Faltantes
Recopilación automática de los documentos no adjuntados o pendientes, estructurada para ser enviada fácilmente por correo electrónico.
Alta
Pendiente


ID
Requerimiento
Descripción
Prioridad
Estado
R-10
Invitaciones por Correo Electrónico
Funcionalidad para enviar el formulario a los usuarios a través de una invitación por correo electrónico.
Alta
Pendiente
R-11
Notificación Automática al Usuario
Envío automático del imprimible de respuestas al correo del usuario que completó la información.
Alta
Pendiente
R-12
Compilación de Documentos Faltantes
Recopilación automática de los documentos no adjuntados o pendientes, estructurada para ser enviada fácilmente por correo electrónico.
Alta
Pendiente


 q
python3 odoo_scaffold.py your_module_name
```

Replace your_module_name with your Odoo module's name.

Module Structure
The script creates directories for controllers, models, security, views, data, and demo, along with necessary Python files.

Customizing the Module
After the module structure is created, add your custom code, views, models, and data as needed.

