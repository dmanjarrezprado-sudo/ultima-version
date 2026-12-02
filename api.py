"""Funciones locales del sistema LocalHelp.

La búsqueda y el registro son demostraciones educativas; no consultan
servicios externos ni envían datos a organizaciones.
"""
from datetime import datetime
import re

_CATEGORIAS = {
    "alimentacion": "Alimentación", "comida": "Alimentación",
    "vivienda": "Vivienda y refugios", "refugios": "Vivienda y refugios",
    "salud": "Salud", "educacion": "Educación", "educación": "Educación",
    "ayuda comunitaria": "Ayuda comunitaria", "empleo": "Empleo",
    "servicios": "Servicios",
}
_RECURSOS = {
    "Alimentación": ["Banco de alimentos local (confirme horarios y requisitos)", "Despensa comunitaria (consulte disponibilidad)"],
    "Vivienda y refugios": ["Centro local de asistencia para vivienda", "Servicio de orientación sobre refugios"],
    "Salud": ["Centro comunitario de salud", "Programa de orientación para servicios médicos"],
    "Educación": ["Centro de apoyo educativo", "Programa comunitario de tutorías"],
    "Ayuda comunitaria": ["Centro de asistencia comunitaria", "Línea local de información sobre servicios sociales"],
    "Empleo": ["Centro de búsqueda de empleo", "Programa de preparación para entrevistas"],
    "Servicios": ["Centro de servicios comunitarios", "Oficina local de orientación social"],
}


def buscar_recursos_por_cp(codigo_postal, category, ciudad="", estado=""):
    """Devuelve recursos de demostración para un código postal y categoría."""
    cp = str(codigo_postal).strip()
    if not re.fullmatch(r"\d{5}", cp):
        raise ValueError("El código postal debe contener exactamente 5 dígitos.")
    categoria = _CATEGORIAS.get(str(category).strip().casefold())
    if categoria is None:
        raise ValueError("Categoría no reconocida. Use Alimentación, Vivienda, Salud, Educación, Ayuda comunitaria, Empleo o Servicios.")
    ubicacion = ", ".join(x.strip() for x in (ciudad, estado) if x and x.strip())
    titulo = f"Resultados de demostración para {cp}" + (f" ({ubicacion})" if ubicacion else "")
    lista = "\n".join(f"{i}. {r}" for i, r in enumerate(_RECURSOS[categoria], 1))
    return f"{titulo}\nCategoría: {categoria}\n\n{lista}\n\nNota: son ejemplos educativos, no centros verificados."


def registrar_solicitud(usuario, necesidad):
    """Valida y confirma una solicitud ficticia durante esta sesión."""
    alias, descripcion = str(usuario).strip(), str(necesidad).strip()
    if not alias or not descripcion:
        raise ValueError("El alias y la descripción de la necesidad son obligatorios.")
    if len(alias) > 60 or len(descripcion) > 500:
        raise ValueError("El alias admite 60 caracteres y la necesidad 500.")
    solicitud_id = "LH-" + datetime.now().strftime("%Y%m%d%H%M%S%f")
    return ("Solicitud registrada correctamente en esta sesión.\n"
            f"ID: {solicitud_id}\nAlias: {alias}\nNecesidad: {descripcion}\n"
            "Estado: Recibida (demostración local)\n"
            "Aviso: el registro no se envía a una organización externa.")
