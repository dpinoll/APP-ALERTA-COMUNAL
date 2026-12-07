from src.boton_panico import boton_listo
from src.sistema_alerta import crear_alerta
from src.serenazgo import avisar_y_salir_patrulla, cerrar
from src.mapa_alerta import ver_en_mapa

pantalla_principal: str = """
----------------------------------------
------ BIENVENIDOS A ALERTA COMUNAL ------
Flujo: Boton de Panico -> Sistema -> Patrulla -> Mapa
1. Enviar alerta de auxilio
2. Salir
"""

print(pantalla_principal)
opcion: int = int(input("Elige una opcion (1-2): "))

if opcion == 1:
    usuario: str = input("Usuario: ")
    segundos: float = float(input("Segundos presionando el boton: "))

    if boton_listo(segundos):
        alerta = crear_alerta(usuario)
        print("Sistema manda: Alerta recibida")

        avisar_y_salir_patrulla(alerta)
        ver_en_mapa(alerta) 

        input("Presiona Enter para cerrar la alerta...")
        cerrar(alerta)
        ver_en_mapa(alerta)
        print("Historial:", alerta["seguimiento"])
    else:
        print("No se envio: presiona el boton al menos 3 segundos.")

elif opcion == 2:
    print("Saliendo...")

else:
    print("Opcion no valida.")