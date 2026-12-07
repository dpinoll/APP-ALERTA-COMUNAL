patrullas = ["PAT-01", "PAT-02"]

def avisar_y_salir_patrulla (alerta: dict) -> None:
    alerta["estado"] = "SISTEMA AVISO A PATRULLA"
    alerta["seguimiento"].append("Sistema avisa a patrulla")

    if patrullas:
        patrulla = patrullas.pop(0)
        alerta["patrulla"] = patrulla
        alerta["estado"] = "PATRULLA SALIO"
        alerta["seguimiento"].append(f"Patrulla {patrulla} sale")
    else:
        alerta["seguimiento"].append("No hay patrullas disponibles para salir")

def cerrar(alerta: dict) -> None:
    alerta["estado"] = "CERRADA"
    if alerta["patrulla"]:
        patrullas.append(alerta["patrulla"])
    alerta["seguimiento"].append("Alerta cerrada")