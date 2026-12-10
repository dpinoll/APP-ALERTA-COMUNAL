# AlertaComunal

Sistema móvil de alerta vecinal y respuesta temprana para el Centro de Control del Serenazgo Municipal. Conecta en tiempo real a los ciudadanos con los operadores de serenazgo para gestionar emergencias, ubicar incidentes con precisión y despachar unidades con evidencia contextual.

## Contexto y operación del sistema
* **Necesidad:** brindar un canal digital inmediato entre vecinos y el Centro de Control del Serenazgo para acelerar la respuesta ante emergencias.
* **Actores principales:**
  * **Ciudadano:** emite alertas SOS, envía ubicación GPS automática y adjunta evidencia fotográfica o de audio.
  * **Operador de Serenazgo:** recibe las alertas en un mapa interactivo en vivo, asigna/despacha patrullas y actualiza el estado de atención.
* **Categorías de emergencia tipificadas:**
  * **Seguridad Ciudadana:** robos, violencia, personas sospechosas o alteración del orden público.
  * **Incendios / Siniestros:** amagos de incendio, fugas de gas o riesgo estructural.
  * **Emergencias Médicas:** accidentes de tránsito, descompensaciones o urgencias vitales.
* **Ciclo de vida de atención (4 estados oficiales):**
  1. **En revisión:** alerta recibida en consola; el operador valida coordenadas y evidencia.
  2. **Despachado:** unidad móvil o patrulla asignada y en ruta hacia el punto GPS.
  3. **Atendido:** personal municipal en el lugar brindando auxilio y controlando el incidente.
  4. **Cerrado:** emergencia resuelta con registro de intervención en el historial[cite: 3].

## Requisitos funcionales (RF)
* **RF01 · Botón de Pánico por Presión Sostenida (3s):** activa la alerta al mantener presionado el botón SOS durante 3 segundos continuos (si se suelta antes, se cancela y reinicia), con selección de categoría, confirmación visual/háptica y reintento automático si no hay red.
* **RF02 · Geolocalización Automática en Tiempo Real:** captura latitud, longitud y margen de error automáticamente al disparar la alerta para mostrarla en el mapa del operador sin pasos extra (o indica si el GPS está apagado para contacto telefónico).
* **RF03 · Registro de Evidencia Multimedia:** permite adjuntar fotografía (cámara o galería con compresión) y grabar nota de voz de hasta 10 segundos con corte automático y reproductor en consola.
* **RF04 · Historial y Trazabilidad de Atenciones:** permite consultar el listado de alertas emitidas, su ficha detallada (fecha, hora, categoría, coordenadas, evidencias y cronología) y el cambio en tiempo real entre los 4 estados[cite: 3].

## Historias y Criterios de Aceptación (CA) para Requisitos Funcionales

* RF01 · Botón de Pánico por Presión Sostenida (3s)
HU1.1 · Activación SOS (Frontend): Elegir categoría y mantener presionado SOS 3s para evitar falsas alarmas. CA: 3s continuos disparan la alerta; soltar antes reinicia el contador.

* HU1.2 · Confirmación y Offline (FE + BE): Recibir confirmación de envío o reintentar sin señal. CA: Muestra 'Alerta enviada' con vibración, o 'Sin red' y reintenta al recuperar conexión.

* RF02 · Geolocalización Automática en Tiempo Real
HU2.1 · Recepción en Consola (BE + BD + FE Web): Ver coordenadas y mapa interactivo para despachar. CA: Registra latitud, longitud y precisión con marcador rojo; muestra dirección referencial y ruta en el detalle.

* HU2.2 · Ubicación Automática (Frontend): Obtener GPS sin escribir dirección. CA: Adjunta coordenadas en segundo plano con permiso, o envía con 'Ubicación GPS no disponible' si el GPS está apagado.

* RF03 · Registro de Evidencia Multimedia
HU3.1 · Fotografía (FE + BE + Storage/BD): Adjuntar foto para evaluar la gravedad. CA: Comprime, previsualiza y envía la foto; el operador la ve nítida en el detalle.

* HU3.2 · Audio Breve ≤ 10s (FE + BE + Storage/BD): Grabar nota de voz de hasta 10 segundos. CA: Se detiene y adjunta automáticamente a los 10s; el operador la escucha con reproductor integrado.

* RF04 · Historial y Trazabilidad de Atenciones
HU4.1 · Seguimiento en Tiempo Real (FE + BE + BD): Ver el avance en 4 estados (En revisión, Despachado, Atendido, Cerrado). CA: Muestra etiquetas por color y actualiza el estado en vivo.

* HU4.2 · Detalle e Historial (BD + Frontend): Consultar alertas pasadas y su auditoría. CA: Abre ficha con fecha, hora, categoría, coordenadas, evidencias y cronología, o muestra 'Aún no tienes alertas registradas' si no hay reportes.

## Requisitos no funcionales (RNF)
* **RNF01 · Rendimiento y Latencia:** transmisión end-to-end menor a **2 segundos** desde la liberación del botón hasta la consola del serenazgo, usando payloads JSON ligeros, WebSockets/MQTT y cola de reintento ante microcortes 3G/4G.
* **RNF02 · Usabilidad y Accesibilidad:** modo de alto contraste **WCAG AAA (≥ 7:1)**, tipografía legible **≥ 18 pt**, retroalimentación por vibración y área táctil del botón SOS **≥ 120×120 dp** para uso bajo estrés o poca luz.
* **RNF03 · Portabilidad y Compatibilidad:** compatibilidad con **Android 10 (API 29)+** e **iOS 14+** (> 95% del parque móvil), adaptación a pantallas de **5.0" a 6.7"** y manejo estándar de permisos de GPS, cámara y micrófono[cite: 3].

### HISTORIAS TÉCNICAS · ATRIBUTOS DE CALIDAD (RNF)Historias y Criterios de Aceptación (CA) para Requisitos No Funcionales

* HU-RNF01 · LATENCIA · Backend + Frontend

* Historia: Como operador del serenazgo, quiero que las alertas se transmitan con latencia mínima (menos de 2 s), para iniciar el despacho sin demoras críticas.

* CA 1 (BDD): Dado que el ciudadano dispara la alerta en red 4G, cuando el payload viaja al servidor central, entonces ingresa a la cola de despacho en menos de 2 segundos.

* CA 2 (BDD): Dado que ocurren 50 alertas simultáneas en hora punta, cuando el servidor procesa las peticiones, entonces mantiene el 99% de respuestas bajo 2 segundos.

* HU-RNF02 · ACCESIBILIDAD · Frontend (UI / UX)

* Historia: Como ciudadano en situación de estrés o poca luz, quiero una interfaz de alto contraste con botones grandes, para activar la alerta sin errores.

* CA 1 (BDD): Dado que activo el modo de alto contraste nocturno, cuando visualizo la pantalla principal, entonces la relación de contraste cumple el estándar WCAG AAA (≥ 7:1).

* CA 2 (BDD): Dado que uso el teléfono con una sola mano bajo estrés, cuando pulso el botón SOS, entonces su área táctil mínima de 120×120 dp evita toques fallidos.

* HU-RNF03 · COMPATIBILIDAD · Frontend (SDK Móvil)

* Historia: Como ciudadano con distintos modelos de smartphone, quiero compatibilidad con versiones móviles vigentes, para operar GPS, cámara y audio sin fallos.

* CA 1 (BDD): Dado que instalo la app en Android 10+ o iOS 14+, cuando ejecuto el flujo completo de alerta, entonces todos los módulos nativos funcionan sin cierres inesperados.

* CA 2 (BDD): Dado que ejecuto la app en pantallas de 5.0' a 6.7', cuando renderiza la interfaz, entonces ningún botón o texto se superpone ni queda recortado.

### Diagrama de User Flow – AlertaComunalSistema: Experiencia y Proceso – Desde el Botón de Pánico hasta el Cierre de Alerta

1. USUARIO (App Móvil)

Abre la Aplicación

Mantiene presionado el Botón de Pánico (3 seg)

Se envía la Alerta de Auxilio (conecta con "Envía la alerta al Centro de Control (Serenazgo)" en la etapa 2)

2. SISTEMA (Backend / API)

Captura GPS y registra la alerta

Envía la alerta al Centro de Control (Serenazgo) (conecta con la etapa 3)

3. SERENAZGO (Centro de Control)

Recibe la alerta con ubicación

Asigna patrulla

Despacha la patrulla al lugar (conecta con "Permite dar seguimiento del incidente" en la etapa 4)

4. SALIDAS / VISUALIZACIÓN

Actualiza el mapa en tiempo real

Muestra la alerta en el mapa

Permite dar seguimiento del incidente   
image_a04f21.png

# INTEGRANTES
- DENILSON PINO LLANTO 
- GILBERT ATOCCSA OSCCO
- DIANA LUZ FERNANDEZ RAMOS



