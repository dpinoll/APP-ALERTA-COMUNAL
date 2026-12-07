def ver_en_mapa(alerta: dict) -> None:
    visible = alerta["estado"] != "CERRADA"
    print(f"Mapa -> Visible: {visible} | Estado: {alerta['estado']} | Patrulla: {alerta['patrulla']}")