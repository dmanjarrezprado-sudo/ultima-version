"""Utilidades matemáticas para LocalHelp."""
import math


def calcular_distancia_haversine(lat1, lon1, lat2, lon2):
    """Calcula la distancia aproximada en kilómetros entre dos coordenadas."""
    try:
        lat1, lon1, lat2, lon2 = (float(v) for v in (lat1, lon1, lat2, lon2))
    except (TypeError, ValueError):
        raise ValueError("Todas las coordenadas deben ser números.") from None
    if not all(math.isfinite(v) for v in (lat1, lon1, lat2, lon2)):
        raise ValueError("Las coordenadas deben ser números finitos.")
    if not -90 <= lat1 <= 90 or not -90 <= lat2 <= 90:
        raise ValueError("La latitud debe estar entre -90 y 90.")
    if not -180 <= lon1 <= 180 or not -180 <= lon2 <= 180:
        raise ValueError("La longitud debe estar entre -180 y 180.")
    lat1, lon1, lat2, lon2 = map(math.radians, (lat1, lon1, lat2, lon2))
    dlat, dlon = lat2 - lat1, lon2 - lon1
    a = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    a = min(1.0, max(0.0, a))
    return 6371.0 * 2 * math.asin(math.sqrt(a))


def dar_formato_tiempo(segundos):
    """Convierte segundos no negativos en horas, minutos y segundos."""
    if isinstance(segundos, bool):
        raise ValueError("El tiempo debe ser numérico y no negativo.")
    try:
        valor = float(segundos)
    except (TypeError, ValueError):
        raise ValueError("El tiempo debe ser numérico y no negativo.") from None
    if not math.isfinite(valor) or valor < 0:
        raise ValueError("El tiempo debe ser numérico y no negativo.")
    horas, resto = divmod(int(valor), 3600)
    minutos, segundos_restantes = divmod(resto, 60)
    return f"{horas}h {minutos}m {segundos_restantes}s"
