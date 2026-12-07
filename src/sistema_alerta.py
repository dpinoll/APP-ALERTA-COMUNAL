def crear_alerta(usuario: str) -> dict:
    return {
        "usuario": usuario,
        "estado": "ALERTA ENVIADA A SISTEMA",
        "patrulla": None,
        "seguimiento": [
            "Alerta enviada a sistema",
            "Sistema manda: Alerta recibida"
        ]
    }