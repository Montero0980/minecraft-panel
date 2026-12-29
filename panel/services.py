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
