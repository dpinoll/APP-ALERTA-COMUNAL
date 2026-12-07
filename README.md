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

## Requisitos no funcionales (RNF)
* **RNF01 · Rendimiento y Latencia:** transmisión end-to-end menor a **2 segundos** desde la liberación del botón hasta la consola del serenazgo, usando payloads JSON ligeros, WebSockets/MQTT y cola de reintento ante microcortes 3G/4G.
* **RNF02 · Usabilidad y Accesibilidad:** modo de alto contraste **WCAG AAA (≥ 7:1)**, tipografía legible **≥ 18 pt**, retroalimentación por vibración y área táctil del botón SOS **≥ 120×120 dp** para uso bajo estrés o poca luz.
* **RNF03 · Portabilidad y Compatibilidad:** compatibilidad con **Android 10 (API 29)+** e **iOS 14+** (> 95% del parque móvil), adaptación a pantallas de **5.0" a 6.7"** y manejo estándar de permisos de GPS, cámara y micrófono[cite: 3].

## Arquitectura y alcance de especificaciones
* **Capas del sistema:**
  * **Frontend (Móvil / Web):** botón SOS de 3s, modo alto contraste, captura de GPS/foto/audio y seguimiento de estados.
  * **Backend (API / WebSockets):** recepción prioritaria (< 2 s), validación de payloads, lógica de estados y notificaciones en tiempo real.
  * **Base de Datos y Almacenamiento:** base de datos geoespacial (**PostGIS**) para alertas y coordenadas `POINT(lat, lng)`, auditoría de tiempos/estados y **Object Storage** para archivos multimedia.
  * **Compartida (Full-Stack):** flujos integrados entre interfaz, servidor y persistencia (representa el 55% de las historias, 6 de 11).
* **Resumen de ingeniería de requisitos:** **4 RF**, **3 RNF**, **11 Historias de Usuario**, **22 Criterios de Aceptación (BDD)**, **Diagrama de Casos de Uso (CU01–CU11)**, **User Flow** y **Matriz de Trazabilidad**[cite: 3].