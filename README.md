# Panel Web de Minecraft

Panel administrativo ligero desarrollado en **Python y Django** para monitorear en vivo un servidor local de Minecraft Java (PaperMC) y gestionar su `whitelist.json` de forma segura.

## Captura

![Panel del servidor de Minecraft](screenshots/panel-dashboard.png)

## Funcionalidades
- **Monitoreo en vivo (`mcstatus`):** consulta el estado del servidor (en línea/apagado), versión, MOTD, latencia (ping) y jugadores conectados.
- **Gestión de Whitelist:** lectura y modificación directa de `whitelist.json` con resolución automática de UUID mediante la API oficial de Mojang.
- **Autenticación y seguridad:** acciones de escritura protegidas con `@login_required` de Django y configuración local aislada mediante variables de entorno (`.env`).
- **Interfaz en tema oscuro:** diseño responsivo con CSS puro e ícono pixel art personalizado.

## Tecnologías utilizadas
- Python 3
- Django
- mcstatus
- python-dotenv
- API de Mojang
- HTML5 / CSS3

## Cómo ejecutarlo localmente

```bash
# 1. Clonar el repositorio
git clone [https://github.com/Montero0980/minecraft-panel.git](https://github.com/Montero0980/minecraft-panel.git)
cd minecraft-panel

# 2. Crear y activar entorno virtual (Windows)
python -m venv venv
.\venv\Scripts\Activate.ps1

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Configurar variables de entorno
copy .env.example .env
# Edita .env con el host, puerto y ruta real de tu servidor

# 5. Aplicar migraciones, crear admin y ejecutar
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
