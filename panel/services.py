import json
import urllib.request
import urllib.error
from pathlib import Path
from django.conf import settings
from mcstatus import JavaServer


def obtener_estado_servidor():
    host = settings.MC_SERVER_HOST
    port = settings.MC_SERVER_PORT

    try:
        server = JavaServer(host, port, timeout=3)
        status = server.status()

        jugadores = []
        if status.players.sample:
            jugadores = [jugador.name for jugador in status.players.sample]

        return {
            'online': True,
            'host': host,
            'port': port,
            'version': status.version.name,
            'motd': status.motd.to_plain(),
            'latencia': round(status.latency, 1),
            'jugadores_online': status.players.online,
            'jugadores_max': status.players.max,
            'lista_jugadores': jugadores,
        }
    except Exception:
        return {
            'online': False,
            'host': host,
            'port': port,
        }


def _ruta_whitelist():
    return Path(settings.MC_SERVER_DIR) / 'whitelist.json'


def leer_whitelist():
    ruta = _ruta_whitelist()
    if not settings.MC_SERVER_DIR or not ruta.exists():
        return []
    try:
        with open(ruta, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return []


def _guardar_whitelist(datos):
    ruta = _ruta_whitelist()
    with open(ruta, 'w', encoding='utf-8') as f:
        json.dump(datos, f, indent=2, ensure_ascii=False)


def _obtener_uuid_mojang(nombre):
    url = f"https://api.mojang.com/users/profiles/minecraft/{nombre}"
    try:
        with urllib.request.urlopen(url, timeout=5) as resp:
            if resp.status == 200:
                data = json.loads(resp.read().decode('utf-8'))
                raw = data['id']
                uuid_formateado = f"{raw[:8]}-{raw[8:12]}-{raw[12:16]}-{raw[16:20]}-{raw[20:]}"
                return uuid_formateado, data['name']
    except (urllib.error.URLError, KeyError, json.JSONDecodeError):
        return None, None
    return None, None


def agregar_a_whitelist(nombre):
    nombre = nombre.strip()
    if not nombre:
        return False, "Escribe un nombre de jugador válido."

    lista = leer_whitelist()
    if any(j.get('name', '').lower() == nombre.lower() for j in lista):
        return False, f"{nombre} ya está en la whitelist."

    uuid_jugador, nombre_oficial = _obtener_uuid_mojang(nombre)
    if not uuid_jugador:
        return False, f"No se encontró la cuenta oficial de Minecraft '{nombre}'."

    lista.append({'uuid': uuid_jugador, 'name': nombre_oficial})
    _guardar_whitelist(lista)
    return True, f"{nombre_oficial} agregado a la whitelist. (Usa /whitelist reload en el servidor si está encendido)."


def eliminar_de_whitelist(nombre):
    lista = leer_whitelist()
    nueva_lista = [j for j in lista if j.get('name', '').lower() != nombre.lower()]
    if len(nueva_lista) == len(lista):
        return False, f"{nombre} no estaba en la whitelist."
    _guardar_whitelist(nueva_lista)
    return True, f"{nombre} eliminado de la whitelist."
