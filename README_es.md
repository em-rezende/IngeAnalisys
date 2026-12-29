# Análisis de Sitio — extensión para IngeTrazo

**Análisis de Sitio para IngeTrazo**: sol 3D, sombras reales, viento, clima EPW,
radiación solar, contexto de OpenStreetMap, masas y lotes con áreas/índices,
anotaciones y exportación PNG — todo sobre el propio modelo.

Es la app web *Análisis de Sitio 3D* convertida en extensión, como un plugin de
SketchUp: no modifica el núcleo, todo entra por `setup(app)` (API de
extensiones 2).

![Análisis de Sitio — pestaña lateral y barra unificada](screenshots/IngeAnalisys.png)

## Autoría y créditos

**Este repositorio es un fork, y el crédito del trabajo no es del fork.** La
cadena es:

| Capa | Autor |
|---|---|
| El plugin `analisis_sitio` original para IngeTrazo — el método y la primera implementación: clima EPW, diagrama solar 3D y sombras reales, vientos, contexto de OpenStreetMap, masas y lotes con áreas e índices, mapas de radiación y de horas de sombra, anotaciones y exportación PNG | **aún no identificado** — ver abajo |
| La app web *Análisis de Sitio 3D* de la que viene el plugin | sus autores (igualmente no identificados) |
| Internacionalización del plugin original — pt-BR, es, en, fr — y el repositorio del que se tomó este fork: [github.com/jufegofoto-cell/IngeAnalisys](https://github.com/jufegofoto-cell/IngeAnalisys) (la cuenta que también registró el plugin en el catálogo de extensiones de IngeTrazo) | **jufegofoto-cell** |
| Este fork, **1.9.2** — las modificaciones de abajo | Ezequiel M. Rezende, [@em-rezende](https://github.com/em-rezende) |

**Quién escribió el plugin original.** En 2026-11, en la
[issue #2](https://github.com/jufegofoto-cell/IngeAnalisys/issues/2) de aquel
repositorio, jufegofoto-cell declaró que el trabajo de base — el clima EPW, el
diagrama solar, los mapas de radiación, las masas y los lotes — *"fue creado
por otra persona"*, que el plugin ya existía en español/portugués y que su
aportación fue solo la internacionalización (pt-BR, es, en, fr). No se ha
encontrado registro público del nombre de ese autor: la ficha
`extensions/analisis_sitio.toml` de
[ingetrazo-extensions](https://github.com/ingelibre/ingetrazo-extensions)
figura con `author = "Jufego"`. Hasta que se confirme, el crédito queda como
**«autor original del plugin `analisis_sitio` (IngeTrazo)»** — si lo escribiste
tú, o sabes quién lo hizo, abre una issue y se corregirá aquí y en
[`CREDITS.md`](CREDITS.md).

Lo que añade este fork (**1.9.2**):

- nueve catálogos de idioma — pt-BR, es, en, de, it, fr, zh-CN, ru, ja
  (`IngeAnalisys/i18n/`);
- el código organizado en carpetas — `tools/`, `i18n/`, `icons/`, un paquete
  con `__init__.py` y `setup(app)`;
- una barra de herramientas unificada con 19 botones e iconos SVG que siguen el
  tema (`tools/toolbar.py`);
- paneles flotantes arrastrables: información y convenciones, y la escala de
  colores de los mapas de radiación y de sombra;
- correcciones de atajos de teclado y de la carga de diálogos, y el empaquetado
  para el catálogo de extensiones (`catalog/`, `dist/`, `scripts/`);
- la **1.9.1** devolvió cinco módulos a la build que funciona y la **1.9.2**
  recuperó los dos paneles arrastrables — ver [`CHANGELOG.md`](CHANGELOG.md).

Detalles de cada cambio y aviso de licencia: [`CREDITS.md`](CREDITS.md).
Los proyectos guardados con el mismo nombre de instalación se abren igual: los
nombres antiguos de valor (`.vista` / `.clima` / `.contexto`) y los nombres de
capa en español/portugués se siguen leyendo (ver
[Datos en el documento](#datos-en-el-documento)).

## Instalación

**Desde el catálogo** (lo fácil): **Extensiones ▸ Gestionar extensiones…**,
busca «Análisis de Sitio», instala y reinicia. El gestor descarga
`dist/IngeAnalisys.zip`, comprueba su SHA-256 y lo descomprime como
`plugins/ingeanalisys/`.

**A mano**, desde este repositorio o desde `dist/IngeAnalisys.zip`:

1. En IngeTrazo: **Extensiones ▸ Abrir carpeta de plugins**
   (Windows `%APPDATA%\ingetrazo\plugins\`, Linux/macOS `~/.local/share/ingetrazo/plugins/`).
2. Copia **solo** la carpeta `IngeAnalisys` (o descomprime
   `IngeAnalisys.zip` dentro de la carpeta de plugins). La ruta debe ser
   `plugins/IngeAnalisys/__init__.py`: una extensión es un paquete de
   Python, y una carpeta que contiene otra carpeta no lo es — IngeTrazo lo
   avisa en el menú en vez de cargarla.
3. Reinicia IngeTrazo. La pestaña **Análisis de Sitio** aparece en la
   bandeja lateral, se crea el submenú **Extensiones ▸ Análisis de Sitio** y
   se añade una barra de herramientas (**Análisis de Sitio**).

Requisitos: IngeTrazo ≥ 0.6.1 (API de extensiones 2). Sin dependencias
extra (PySide6 + NumPy, ya incluidos).

Las dos formas instalan el mismo código: la extensión es una carpeta con
`setup(app)` y ninguna subclase de `Tool` a nivel de módulo (la herramienta de
un clic se crea dentro de una función, `tools/pick_tool.py`), así que no añade
herramientas de dibujo ni entradas extra en el menú de Extensiones.

Los datos del documento, en cambio, se guardan bajo el nombre de la carpeta en
la que está instalada la extensión (`app.key`): un proyecto guardado con
`plugins/IngeAnalisys/` lo lee esa instalación, y uno guardado con
`plugins/ingeanalisys/` (la del catálogo) esa otra. Lo que se lee igualmente
son los nombres antiguos de valor (`.vista` / `.clima` / `.contexto`) y los
nombres de capa en español/portugués (`Masas`, `Lotes`, `Contexto OSM`,
`Radiación solar`) — `tools/data.py` (`_LEGACY_KEYS`) y
`tools/i18n.migrate_layers()`.

## Publicar en el catálogo de extensiones

`catalog/ingeanalisys.toml` es la ficha para el repositorio
[`ingetrazo-extensions`](https://github.com/ingelibre/ingetrazo-extensions):
nombre, resumen y licencia en español/inglés/portugués, la dirección de
descarga (`…/v1.9.2/dist/IngeAnalisys.zip`) y el SHA-256 de ese archivo
exacto.

1. `python scripts/build_zip.py --update-catalog` — genera
   `dist/IngeAnalisys.zip` (una carpeta, con `__init__.py` dentro) y escribe
   la versión y el hash en la ficha.
2. `python scripts/check_plugin.py` — importa el paquete como lo hace
   IngeTrazo y comprueba la ficha, el ZIP y la imagen contra las reglas de
   aquel repositorio.
3. Commit, etiqueta (`v1.9.2`) y push. La etiqueta forma parte de la
   dirección de descarga: lo que revisó una persona no puede cambiar después.
4. En `ingetrazo-extensions`, crea `extensions/ingeanalisys.toml` con el
   contenido de `catalog/ingeanalisys.toml` y sube
   `screenshots/ingeanalisys.jpg` (hecho por
   `python scripts/make_screenshot.py`, por debajo de 600 KB). Abre el pull
   request.

Una versión nueva es una etiqueta nueva, un ZIP nuevo y una ficha con
`version`, `download` y `sha256` actualizados — nada más. Lista de pasos lista
(en portugués, con los comandos y el camino por el navegador):
[`SUBIR_GITHUB.md`](SUBIR_GITHUB.md).

## Idiomas

La extensión incluye **inglés** (claves integradas), **portugués (Brasil)**,
**español**, **alemán**, **italiano**, **francés**, **chino simplificado**,
**ruso** y **japonés** en `IngeAnalisys/i18n/` (`pt-BR.json`, `es.json`,
`de.json`, `it.json`, `fr.json`, `zh-CN.json`, `ru.json`, `ja.json`). Las
claves son las propias cadenas en inglés, así que `en.json` es un objeto vacío
(`{}`) y el inglés funciona siempre, con o sin catálogo. El idioma se resuelve
en este orden:

1. `i18n.set_language(<explícito>)` — mayor prioridad.
2. `core.i18n.current_language()` de IngeTrazo (o
   `app.settings["language"]` cuando el host lo expone).
3. Locale del sistema vía `QLocale.system()`:

   - `pt*` → `pt-BR`
   - `es*` → `es`
   - `de*` → `de`
   - `it*` → `it`
   - `fr*` → `fr`
   - `zh*` → `zh-CN`
   - `ru*` → `ru`
   - `ja*` → `ja`
   - cualquier otro → `en`

   Las variantes regionales se normalizan a esos códigos (por ejemplo
   `pt-PT` → `pt-BR`, `es-AR` / `es-MX` → `es`, `de-AT` / `de-CH` → `de`,
   `zh-TW` / `zh-HK` → `zh-CN`); la tabla de alias es `_ALIASES`, en
   `tools/i18n.py`.

Las claves ausentes vuelven a la cadena en inglés, así que una traducción
parcial nunca rompe la interfaz. Para cambiar el idioma en tiempo de
ejecución:

```python
import importlib, sys
# El host carga el paquete por ruta, como ingetrazo_plugin_<carpeta>: el nombre
# depende de la carpeta (IngeAnalisys a mano, ingeanalisys desde el catálogo).
pkg = next(k for k, m in sys.modules.items()
          if (getattr(m, "__file__", "") or "").replace("\\", "/")
              .endswith("/IngeAnalisys/__init__.py")
          or (getattr(m, "__file__", "") or "").replace("\\", "/")
              .endswith("/ingeanalisys/__init__.py"))
i18n = importlib.import_module(pkg + ".tools.i18n")
i18n.set_language("es")             # o "pt-BR", "de", "it", "fr",
                                    # "zh-CN", "ru", "ja", "en"
```

Luego reconstruye el panel/dock (recargando la extensión) para que las
etiquetas creadas en tiempo de construcción tomen el nuevo idioma. En la
próxima apertura, el idioma se **redetecta** desde el host / locale del SO;
`set_language(...)` no se guarda en el documento.


## El panel, sección por sección

La pestaña lateral sigue el mismo orden que la app web. Cada sección es
plegable; el número del título corresponde al orden de la pestaña.

### 1 · ☁ Cargar archivo EPW

- **Abrir archivo EPW…** — lee el archivo (UTF-8 o Latin-1) y guarda una
  copia compacta y redondeada en el `.igz` (`≈ 400 kB`). El EPW original no
  es necesario para reabrir el documento. El diálogo de archivo abre en la
  carpeta **Descargas** del usuario.
- **Usar la ubicación del EPW para el sitio** — cuando está marcado, las
  coordenadas y el huso del EPW pasan a ser la ubicación del proyecto
  (`scene.georef` de IngeTrazo).
- **Pista** — mientras no hay EPW, el panel dice dónde conseguir archivos
  gratuitos (`climate.onebuilding.org`, `energyplus.net/weather`) y que el
  EPW queda guardado dentro del `.igz`.
- **Periodo de análisis** — rango de meses (`m0`–`m1`) y rango de horas
  (`h0`–`h1`). Los periodos pueden dar la vuelta al año (nov → feb) o a la
  noche (20 → 6).
- **Estadísticas** del periodo: horas, T media (con mín–máx), HR media,
  viento medio, calmas y los tres sectores dominantes (no adyacentes).
- **Quitar EPW** — limpia el clima guardado. Un paso de deshacer.

### 2 · ◉ Ubicación

- **Buscar dirección o pegar «lat, lon»** — geocodifica con el geocoder de
  IngeTrazo, o acepta `lat, lon` escrito directamente.
- **Elegir en el mapa…** — abre el selector de ubicación de IngeTrazo sobre
  el mapa base actual.
- **Latitud / Longitud / Aplicar coordenadas** — fija el datum manualmente.
- **Zona horaria** — `Automática (por longitud)` o un desfase UTC fijo.
- **Nombre** — nombre libre del sitio; usado en exportaciones y en el panel
  de información.

Mover el sitio cuando el proyecto ya tiene ubicación pide confirmación: el
origen pasa al nuevo punto y la geometría conserva sus coordenadas locales.

### 3 · ➤ Norte del proyecto

- **Dial + ángulo numérico (horario desde +Y)** — dónde queda el norte
  geográfico en el modelo. Gira el sol, el diagrama solar, el mapa base y
  el terreno 3D; **la geometría no se mueve**.
- **0° / −15° / +15°** — ajustes rápidos.
- **Desde la arista seleccionada (apunta al norte)** — dos formas de usarlo:
  - **Panel**: selecciona una sola arista del modelo (dibujada sur → norte) y
    pulsa el botón del panel. El ángulo se calcula al momento.
  - **Barra (`➤`)**: pulsa el botón y haz clic en la arista directamente en la
    vista 3D. El plugin vigila la selección cada 150 ms y aplica el norte en
    cuanto hay exactamente una arista seleccionada.

### 4 · ☀ Fecha, hora y sombras

La fecha y la hora aquí son las **reales** usadas por las sombras de
IngeTrazo: mover una mueve las sombras del modelo, y mover las sombras
(desde el panel Sombras) mueve este panel. Una sola verdad.

- Slider de **Fecha** (1–365) y slider de **Hora** (0–24 en pasos de 15
  minutos).
- Botones **Equinoccio mar / Solsticio jun / Equinoccio sep / Solsticio
  dic**: saltan a los equinoccios y solsticios.
- **▶ Animar recorrido solar / ■ Detener** — recorre el día a 0,25 h por
  cuadro. El recorrido también mueve las sombras reales; se puede detener
  desde el panel o la barra.
- **Sombras proyectadas (sol real)** — alterna `scene.shadows.enabled`
  (misma acción que el botón Sombras de la barra de IngeTrazo).
- **Oscuridad** — oscuridad de las sombras (0–100 %).
- **Información del sol** — altitud, azimut, amanecer/ocaso, horas de sol
  hoy y clima a la hora actual (del EPW, si hay).

#### Diagrama solar (subsección)

- **Mostrar diagrama solar** — encendido/apagado general del diagrama 3D
  en la vista.
- **Radio del diagrama** y **Centro (X, Y, Z)** — geometría de la cúpula
  del cielo. **Elegir centro…** ejecuta una herramienta de un clic para
  posicionarlo; **Origen** vuelve a (0, 0, 0).
- **Trayectorias (día 21 de cada mes)** — casillas de selección por mes a
  dibujar.
- **Banda anual (solsticio a solsticio)**, **Analemas horarios**,
  **Trayectoria del día seleccionado**, **Etiquetas de horas y meses**,
  **Rayo solar al centro** — alternancias.
- Botones de color **Diagrama / Sol**.

### 5 · ≋ Vientos

- **Rosa de los vientos** — basada en EPW, 16 sectores × 5 rangos de
  velocidad. El periodo es el de la sección 1. Colores: **Ámbar / Azul /
  Turquesa / Verde / Violeta / Rojo / Gris / Personalizada**. El par de
  colores **Calma → fuerte** solo aplica a la paleta `Personalizada`.
- **Rosa de vientos 3D en el suelo (requiere EPW)** — dibuja la misma rosa
  en el suelo. Tiene **opacidad** y **tamaño (× R)**.
- **Flecha del viento horario (EPW, azul)** — muestra el viento a la hora
  actual de la sección 4.
- **Flechas de viento / Animar flujo** — dibuja las flechas de la tabla de
  vientos; `Animar` hace pulsar la cinta.
- **Tabla de direcciones** — una fila por flecha: encendido/apagado,
  etiqueta, dirección (de dónde viene el viento), velocidad (m/s), color.
  Doble clic en el color para cambiarlo. **+ Añadir** / **Quitar**.
- **Aplicar vientos dominantes (EPW)** — sustituye la tabla por los tres
  sectores dominantes del EPW (también en la barra, con el botón `◑`).


### 6 · ☵ Datos climáticos

- Gráfico de **temperatura y humedad relativa mensual** del EPW (año
  completo, independientemente del periodo de análisis).
- **Guardar gráficos (PNG)…** — guarda la rosa de los vientos y el gráfico
  mensual en disco. El diálogo abre en la carpeta **Documentos** del usuario
  con el nombre `climate.png`, y produce `<stem>_rose.png` y
  `<stem>_months.png`.

### 7 · ▦ Mapa base y contexto

**Mapa base** (es la capa de mapa base del propio IngeTrazo):

- **Cartografía** — presets más **URL de teselas personalizada (XYZ)…**
- **URL** — solo aparece con `Personalizada` seleccionada. Debe contener
  `{z}`, `{x}`, `{y}`.
- **Extensión** (m) y **Zoom** (`Automático` o fijo).
- **Descargar mapa base**.
- **Mostrar mapa** y **Opacidad** — actúan sobre la capa de teselas viva.

**Edificios de contexto (OpenStreetMap)**:

- **Radio** y **Altura por defecto** — parámetros de la consulta Overpass.
- **Apoyar en el terreno 3D (si existe)** — cuando el terreno de IngeTrazo
  está activo, cada edificio se apoya en la cota más baja del terreno bajo
  su huella.
- **Cargar edificios 3D** — ejecuta la descarga Overpass en un hilo de
  fondo; el hilo principal solo toca el documento cuando llega la
  respuesta.
- **Mostrar edificios** — oculta/muestra el grupo de contexto (capa
  bloqueada `OSM Context`; la capa guarda el nombre canónico en inglés en el
  documento y se muestra traducida).
- **Color** y **Opacidad** — reestilizan el grupo sin reconstruirlo.
- **Escala de altura** — multiplica la altura de todos los edificios
  (`×`). Se aplica en **Aplicar**.
- **Editar edificios: clic en la vista** — convierte los clics de
  `Seleccionar` en edificios de contexto en selección. El panel
  **Edificio** debajo muestra el nombre del edificio elegido y permite
  cambiar **Altura** y **Base**, **Ocultar**, o **Mostrar ocultos** para
  todos.
- **Quitar contexto** — elimina el grupo OSM (un paso de deshacer).

### 8 · ⬛ Masas y lotes

Una **masa** es un grupo normal del modelo que recuerda su planta, altura,
cota base y tipo en `group.ext[<clave>]`, donde `<clave>` es el nombre de la
carpeta en la que está instalada la extensión (`app.key`). Se mueve, gira,
pinta, exporta a OBJ/SKP/IFC como cualquier otro grupo, y **proyecta sombra**.
Un **lote** es lo mismo sin altura (planta plana con área).

- **⬛ Masa desde selección** / **▬ Lote desde selección** — convierten
  la(s) cara(s) horizontal(es) seleccionada(s) en masas/lotes. La cara se
  vuelve la base y se quita del modelo suelto (un paso de deshacer).
- **Altura inicial** y **Altura de piso** — valores usados al crear nuevas
  masas.
- **Lista de masas** — una fila por masa/lote con su tipo, altura, pisos y
  área. Seleccionar una fila abre las propiedades debajo.
- **Propiedades**: **Nombre**, **Tipo** (Masa / Lote), **Altura**,
  **Pisos** (recalcula la altura a partir de la altura de piso), **Cota
  base**, **Color**, **Opacidad**.
- **Estadísticas**: área en planta, perímetro, volumen, área construida
  (con conteo de pisos), cota superior.
- **⟲ 15° / ⟳ 15° / Duplicar / Seleccionar / Eliminar** — operaciones de
  un clic.
- **Resumen** bajo la lista: número de masas, huella total, área
  construida, volumen, área de lotes, índice de ocupación, índice de
  construcción.

### 9 · ⌖ Anotaciones

- **Buscar icono** — filtra la lista de iconos por nombre en inglés o
  traducido.
- **Lista de iconos** — clic para elegir el icono de la próxima anotación.
- **⌖ Punto (clic en la vista)** — herramienta de captura, punto simple.
- **★ Con el icono elegido** — herramienta de captura, usa el icono
  elegido.
- **Lista de anotaciones** — una fila por anotación.
- **Texto** — etiqueta. **Usar icono elegido** / **Quitar icono** /
  **Eliminar**.
- **Estilo de las anotaciones**: colores **Icono · Texto · Línea**,
  **Fondo circular / etiqueta**, **Tamaño**, **Altura**, **Línea guía al
  terreno**, **Mostrar texto**. **Aplicar estilo a todas** limpia las
  sustituciones por anotación para que todas usen el estilo actual.
- Con la herramienta Seleccionar, clic en una anotación la selecciona;
  **Supr** la borra.

### 10 · ◐ Visualización

- **Mostrar el análisis en la vista** — encendido/apagado general
  (`view["on"]`).
- **Brújula y grados** — dibuja la brújula graduada.
- **Anillos** — conteo, paso, color.
- **Escala de etiquetas** — multiplicador de tamaño para todas las
  etiquetas del canvas.
- **Convenciones** — leyenda viva de todo lo visible en la vista (símbolo
  + nombre; los valores viven en sus secciones).
- **Vistas** — **Planta**, **Iso SE/SO/NE/NO**, **Aérea**, **Desde el
  sol**, **Encuadrar**, **Persp./Paral.**


### 11 · ☀ Radiación solar y sombras

Ambos cálculos corren sobre el propio modelo y dejan un grupo coloreado en
la vista, en la capa `Solar Radiation` (nombre canónico en el documento; la
etiqueta se muestra traducida, «Radiación Solar» en es). **Solo se muestra un
mapa a la vez** — el selector **Resultado en la vista** de la sección 11
alterna entre ellos: lista «Ninguno» más los mapas que ya existen («Mapa de
radiación solar», «Estudio de sombras (horas de sombra)»), y **Quitar el
resultado mostrado** elimina el grupo del mapa en un paso de deshacer.

**Entradas comunes (ambos estudios)**:

- **Superficies** — Todo el modelo (sin contexto OSM) / Masas y lotes /
  Selección (caras o grupos) / Solo el suelo.
- **Resolución** — Por superficie (un color por cara), o malla de
  2 / 1 / 0,5 m.
- **Suelo alrededor** con margen — añade una malla de suelo cuadrada bajo
  el modelo (recortada bajo las bases de edificios y lotes).

**Radiación solar incidente**:

- **Periodo** — Día de la sección 4 / Un mes / Periodo de análisis
  (sección 1) / Año completo.
- **Albedo del suelo** — 0 … 0,9.
- **☀ Calcular radiación** — ejecuta el cálculo.
- Método: **directa** con sombras de toda la geometría visible (contexto
  incluido) + **difusa isótropa** con la vista real al cielo (145 parches
  de Tregenza) + **reflejada por el suelo** (albedo). Clima del EPW, o
  cielo despejado teórico cuando no hay EPW cargado (la pista bajo el botón
  lo dice).
- **Resultado**: kWh/m², con una **escala de color flotante** (arrastrable,
  ver abajo) que se puede alternar en **Mostrar panel flotante de la escala
  (radiación / sombras)**.
- **Colores**: Ecotect / Grises / Térmica.
- **Escala automática (mín–máx)** o **Mínimo / Máximo** fijados a mano.

**Estudio de sombras**:

- **Desde / Hasta** e **Intervalo** (15 / 20 / 30 / 60 min). Por defecto:
  el día de la sección 4.
- **◑ Calcular estudio de sombras** — ejecútalo.
- Cada celda acumula las **horas en sombra** en cada posición del sol
  muestreada (sombra proyectada y propia).
- **Mostrar**: **Horas de sombra** u **Horas de sol (asoleamiento)**. Los
  colores se mantienen por punto al alternar entre los dos — solo cambian
  las etiquetas.
- **Colores**: Grises (blanco = sol, negro = sombra), **Ecotect por horas**
  (una clase por hora, amarillo = sol → azul marino = sombra), Térmica.

Los dos mapas son **grupos bloqueados en la capa `Solar Radiation`**: se
guardan en el `.igz`, se eliminan en un paso de deshacer, y nunca
interfieren con la selección.

### 12 · ⇩ Exportar imagen

- **Resolución** — FHD / 2K / 4K / 5K.
- **Exportar imagen (PNG)…** — guarda la vista actual con todo el análisis
  encima, incluidos el panel de información y la escala de
  radiación/sombras cuando están encendidos (ver
  [Paneles flotantes](#paneles-flotantes)). El diálogo abre en la carpeta
  **Documentos** del usuario con el nombre `<nombre_del_sitio>_analysis.png`,
  donde cada carácter que no sea letra o dígito pasa a `_`
  (`tools/panel.py`, `_stem()`), o `site_analysis.png` cuando el sitio no
  tiene nombre.
- **Título del panel** y **Posición** (SD / SI / ID / II) — el título del
  panel de información y la esquina que ocupa **en la imagen exportada**; en
  pantalla los dos paneles se arrastran con el ratón (sección siguiente).
- **Mostrar panel flotante de información y convenciones** — alterna el
  panel. Viene **oculto al iniciar**: es un ajuste de sesión, no del
  documento (un `.igz` no lo reactiva al abrir).

## Paneles flotantes

La extensión muestra dos **cajas arrastrables** sobre la vista 3D
(`FloatingBox` en `tools/drawing.py` — un widget transparente con su propio
`paintEvent`; el dibujo en sí es `Overlay._notes()` y
`Overlay._rad_legend()`, que ahora reciben el rectángulo del widget en vez de
toda la viewport):

- **Análisis de Sitio** — el panel de información y convenciones, activado
  por la casilla **Mostrar panel flotante de información y convenciones** de
  la sección 12 (o `Shift+I`). Muestra el sitio, la fecha, la hora, el sol, el
  clima a la hora actual, una leyenda viva de todo lo visible y la media
  climática del periodo de análisis. Viene **oculto al iniciar**: el
  encendido/apagado es un ajuste de sesión (`sitio.show_notes`), así que un
  `.igz` no lo vuelve a activar. Empieza en la esquina superior izquierda y
  conserva esa esquina cuando la viewport cambia de tamaño.
- **Radiación / Sombras** — la escala de colores del mapa de radiación o de
  sombras que se muestra en ese momento, activada por **Mostrar panel
  flotante de la escala (radiación / sombras)** de la sección 11. Solo
  aparece cuando hay un mapa visible **y** esa casilla está marcada, y empieza
  en la esquina superior derecha.

Las dos se pueden **arrastrar con el ratón** a cualquier punto de la vista. Su
posición en pantalla es un ajuste de sesión, no un valor del documento: lo que
el `.igz` guarda es el título del panel de información (`view.notes_title`),
la esquina usada en la exportación (`view.notes_corner`) y la casilla de la
escala (`rad.legend`).

**Exportación PNG.** `Overlay.draw(..., export=True)` dibuja las dos cajas por
su cuenta, así que la imagen exportada siempre las lleva: el panel de
información en la esquina elegida en **Posición** de la sección 12 y la escala
de colores en la esquina superior derecha (desplazada debajo o al lado del
panel de información si se solaparan), sea cual sea su posición en pantalla.


## Barra de herramientas

Se crea una barra horizontal unificada (**Análisis de Sitio**) en `setup()`.
Es `Movable` y `Floatable`, tiene un `objectName` distinto
(`analisis_sitio_toolbar`: el host puede guardar y restaurar la posición, y un
nuevo `setup()` sustituye la barra en vez de añadir otra), y se puede ocultar
por el menú nativo **Ver ▸ Barras de herramientas**.

Cada botón usa **un solo archivo SVG de `icons/`** — no hay variantes
`_light`. Los archivos traen dos tokens, `currentColor` para los trazos y
`__ACCENT__` para el relleno de acento, y `tools/icons.py` los sustituye en el
texto del SVG por el color de línea de IngeTrazo (`views.theme.icon_ink()`,
Preferencias ▸ **Color de línea de los iconos**) y por el color de acento
(`views.theme.accent_color()`, Preferencias ▸ General ▸ **Color de acento**)
antes de montar el `QSvgRenderer`; los renderizadores se cachean por
`(archivo, ink, accent)`, así que un cambio de tema o de acento es solo otro
renderizador. Los iconos llegan a Qt como un `QIconEngine`: siguen la razón de
píxeles del dispositivo (nítidos al 125 / 150 / 200 %) y el tamaño de icono
de barra del host (`views.icons.toolbar_icon_px()` — 20 / 24 / 32 / 40 px,
Preferencias ▸ General ▸ **Iconos de la barra de herramientas**). Un cambio de
paleta, estilo o tamaño de icono repinta los botones (`refresh_icons()`). Si
falta un SVG, el botón recurre a un glifo Unicode para que nada se rompa.
Algunos archivos conservan colores propios (`epw.svg`, `wind.svg`).

Los botones están agrupados exactamente en el mismo orden que las secciones
del panel (1 a 12), con un separador antes del botón de encender/apagar el
panel al final.

| Icono | Tooltip | Acción | Atajo |
|---|---|---|---|
| <img src="IngeAnalisys/icons/epw.svg" width="22">        | Abrir EPW…                      | `panel._on_open_epw()`           | `Shift+Y`     |
| <img src="IngeAnalisys/icons/pin.svg" width="22">        | Elegir ubicación en el mapa…    | `panel._on_pick_map()`           | `Shift+K`     |
| <img src="IngeAnalisys/icons/north.svg" width="22">      | Definir norte de la arista      | `panel._on_pick_north_edge()`    | `Shift+C`     |
| <img src="IngeAnalisys/icons/eye.svg" width="22">        | Mostrar / ocultar el análisis   | `act.toggle_analysis(sitio)`     | `Shift+H`     |
| <img src="IngeAnalisys/icons/play.svg" width="22">       | Animar el recorrido solar       | `panel._on_anim()`               | `Shift+Space` |
| <img src="IngeAnalisys/icons/wind.svg" width="22">       | Aplicar vientos dominantes (EPW)| `panel._on_dominant()`           | `Shift+W`     |
| <img src="IngeAnalisys/icons/chart.svg" width="22">      | Guardar gráficos del clima (PNG)…| `panel._on_save_charts()`       | `Shift+G`     |
| <img src="IngeAnalisys/icons/basemap.svg" width="22">    | Descargar mapa base             | `panel._on_basemap()`            | `Shift+B`     |
| <img src="IngeAnalisys/icons/osm.svg" width="22">        | Cargar edificios de OSM         | `panel._on_osm()`                | `Shift+O`     |
| <img src="IngeAnalisys/icons/osm_off.svg" width="22">    | Quitar contexto OSM             | `act.set_context(sitio, None, …)`| `Shift+Delete`|
| <img src="IngeAnalisys/icons/mass.svg" width="22">       | Masa desde caras                | `panel._make_masses("mass")`     | `Shift+M`     |
| <img src="IngeAnalisys/icons/lot.svg" width="22">        | Lote desde caras                | `panel._make_masses("lot")`      | `Shift+L`     |
| <img src="IngeAnalisys/icons/star.svg" width="22">       | Anotar con el icono elegido     | `panel._place_pin(True)`         | `Shift+A`     |
| <img src="IngeAnalisys/icons/view_top.svg" width="22">   | Vista en planta                 | `panel.set_view("top")`          | `Shift+5`     |
| <img src="IngeAnalisys/icons/fit.svg" width="22">        | Encuadrar el sitio              | `panel.set_view("fit")`          | `Shift+0`     |
| <img src="IngeAnalisys/icons/sun.svg" width="22">        | Calcular radiación              | `panel._on_rad()`                | `Shift+R`     |
| <img src="IngeAnalisys/icons/export.svg" width="22">     | Exportar PNG…                   | `panel._on_png()`                | `Shift+E`     |
| <img src="IngeAnalisys/icons/info.svg" width="22">       | Mostrar / ocultar panel de información | `panel._on_notes(checked)` | `Shift+I`     |
| <img src="IngeAnalisys/icons/panel.svg" width="22">      | Mostrar / ocultar el panel de análisis | `app.show_panel(dock)` / `dock.hide()` | `Shift+P` |

`👁`, `▶`, `🎛` y `⚙` son **checkable** y se mantienen en sincronía con el
documento (`view["on"]`), el timer de animación del sol
(`sitio.animating_sun`), el panel de información (`sitio.show_notes`) y la
visibilidad del dock. La sincronización se hace desde `panel.refresh()`,
así que cualquier ruta que actualice el panel (cambio en el documento,
interacción del usuario, acción de menú) también actualiza la barra.

### Personalizar la barra

- **Añadir una acción**: en `tools/toolbar.py`, añade una llamada `_add(...)`
  en `build()` y coloca el SVG en `icons/`. La llamada recibe el glifo Unicode
  de reserva, el nombre del SVG, el tooltip (traducido por `tr()`), el slot,
  el atajo y los indicadores `checkable` / `checked`. Los botones deben llamar
  a `panel.*` o `actions.*` — nunca contener lógica de negocio. Los tooltips
  nuevos deben añadirse a **todos** los catálogos en `i18n/`.
- **Quitar un botón**: borra la llamada `_add(...)` correspondiente.
- **Persistir estado**: la barra tiene `objectName`; si el host llama a
  `QMainWindow.saveState()/restoreState()`, la posición (y visibilidad) se
  restaura al reiniciar.
- **Recargar**: `register()` busca en la ventana una barra con el mismo
  `objectName` y la quita antes de montar la nueva, así que volver a ejecutar
  `setup()` nunca deja dos barras.


## Dónde empiezan los diálogos

Para no abrir en la carpeta de instalación de IngeTrazo, los diálogos de
archivo empiezan en carpetas del usuario:

- **Abrir EPW…** → la carpeta **Descargas**.
- **Guardar gráficos (PNG)…** → la carpeta **Documentos**, nombre sugerido
  `climate.png`.
- **Exportar imagen (PNG)…** → la carpeta **Documentos**, nombre sugerido
  `<nombre_del_sitio>_analysis.png` (lo que no sea letra o dígito pasa a `_`),
  o `site_analysis.png` cuando el sitio no tiene nombre.

Siempre puedes ir a otra carpeta desde el propio diálogo.

## Datos en el documento

`<clave>` es el nombre de la carpeta en la que está instalada la extensión
(`IngeAnalisys` a mano, `ingeanalisys` desde el catálogo) — es lo que
IngeTrazo devuelve en `app.key`. Bajo esa clave el documento guarda:

| Valor | Dónde |
|---|---|
| Anotaciones y vientos, con deshacer | `plugin_data[<clave>]` (`app.set_document_data`) |
| Ajustes de visualización | `plugin_data[<clave>.view]` |
| El EPW compacto (`≈ 400 kB`) | `plugin_data[<clave>.climate]` |
| Los edificios de OpenStreetMap | `plugin_data[<clave>.context]` |
| Parámetros de una masa, un lote, un grupo de mapa o el grupo de contexto | `group.ext[<clave>]` |

Los documentos antiguos que aún usan los nombres anteriores de valor
(`.vista` / `.clima` / `.contexto`) se siguen leyendo (`tools/data.py`,
`_LEGACY_KEYS`) y se vuelven a escribir con los nombres actuales. Las capas se
crean con los nombres canónicos en inglés — `Masses`, `Lots`, `OSM Context`,
`Solar Radiation` — y se muestran traducidas
(`tools/i18n.translate_layer()`), así que el documento es neutro de idioma; los
nombres en español/portugués de los documentos antiguos (`Masas`, `Lotes`,
`Contexto OSM`, `Radiación solar`) se renombran en `setup()` mediante
`tools/i18n.migrate_layers()`.

El *otro* nombre de carpeta no es reserva: los valores se leen bajo la carpeta
en la que está instalada la extensión, así que un proyecto guardado cuando la
carpeta se llamaba `IngeAnalisys` lo lee una instalación con ese nombre, y uno
guardado por `plugins/ingeanalisys/` (el del catálogo) esa otra (ver
[`CHANGELOG.md`](CHANGELOG.md), 1.9.1).

## Diferencias con la app web

- **Importación** (OBJ/DXF), **modelado** y **exportación OBJ** son tarea
  de IngeTrazo; la extensión trabaja sobre el modelo actual.
- **Tonalidad del mapa (claro/oscuro)** y **recolorear áreas verdes** no
  aplican: el mapa es la capa de mapa base de IngeTrazo (sí tiene
  opacidad).
- **Biblioteca de iconos** usa glifos Unicode para anotaciones. En sistemas
  sin fuente de emoji, la anotación dibuja un punto de color en lugar del
  glifo ausente. La **barra de herramientas** usa iconos SVG de `icons/`.
- **Las anotaciones son siempre verticales** (la opción "en el suelo" de
  la app web no existe).
- **Extra**: una barra unificada con 19 botones (la app web no tiene
  ninguna) y dos paneles flotantes arrastrables.

## Limitaciones conocidas

- Las anotaciones se dibujan siempre de frente al usuario; la opción "en el
  suelo" de la app web no existe aquí.
- La tonalidad clara/oscura del mapa base es la de IngeTrazo; solo su
  opacidad es ajustable desde esta extensión.
- Los glifos de los iconos en las anotaciones dependen de las fuentes
  instaladas en el sistema. Si falta un glifo, se dibuja un punto de color.
- Algunos atajos pueden chocar con otras extensiones o con el host. Todos los
  atajos están en `tools/toolbar.py` y se pueden cambiar libremente.
- Cuatro mensajes de estado de la sección 3 (los botones de «norte desde la
  arista seleccionada» y su tooltip) siguen escritos directamente en portugués
  en `tools/panel.py` y no tienen entrada en los catálogos, así que se leen
  igual en todos los idiomas.
- Algunos archivos de icono conservan colores fijos (`epw.svg`, `wind.svg`)
  en vez de seguir el color de línea y el acento del tema.


## Estructura de los archivos

```
IngeAnalisys/            la extensión en sí — la carpeta que instala IngeTrazo
  __init__.py          setup(app): i18n, panel, dock, overlay, pickables,
                       menús, menú contextual, outliner, barra
  tools/
    __init__.py        marcador de paquete
    actions.py         operaciones sin interfaz (usadas por panel, menús, tests)
    charts.py          rosa de los vientos y clima mensual
    climate.py         EPW, estadísticas, rosa, paletas OKLab
    core.py            controlador: sitio, hora (= sombras), clima, animación
    data.py            valores del documento + paso de deshacer; helpers de etiqueta
    drawing.py         todo lo que se dibuja sobre la vista + FloatingBox
    export.py          imagen PNG y gráficos del clima
    geometry.py        prismas, masas, contexto; nombres canónicos de capa
    i18n.py            tr(), set_language(), translate_layer(), migrate_layers()
                       (catálogos en <paquete>/i18n/, un nivel arriba)
    icons.py           cargador de SVG que sigue el tema: currentColor y
                       __ACCENT__ se cambian por el ink y el acento del host,
                       en un QIconEngine que sigue la razón de píxeles
                       (SVG en <paquete>/icons/, un nivel arriba)
    osm.py             descarga Overpass en hilo de fondo
    panel.py           la pestaña lateral (secciones 1–12)
    pick_tool.py       herramienta de un clic con inferencias
    radiation.py       radiación incidente y horas de sombra (ray tracing)
    solar.py           trayectorias, analemas, banda, salida/puesta del sol
    toolbar.py         barra unificada (19 botones)
  i18n/
    en.json            inglés — un objeto vacío ({}): las claves son las cadenas
    pt-BR.json         portugués (Brasil)
    es.json            español
    de.json            alemán
    it.json            italiano
    fr.json            francés
    zh-CN.json         chino simplificado
    ru.json            ruso
    ja.json            japonés
  icons/               un SVG por acción, sin variantes _light: los trazos usan
                       currentColor y el relleno __ACCENT__, cambiados en
                       tiempo de ejecución por el ink y el acento del tema
    basemap.svg  chart.svg  epw.svg  export.svg  eye.svg  fit.svg  info.svg
    lot.svg  mass.svg  north.svg  osm.svg  osm_off.svg  panel.svg  pin.svg
    play.svg  star.svg  sun.svg  sun_center.svg  view_top.svg  wind.svg
catalog/
  ingeanalisys.toml    la ficha para copiar en ingetrazo-extensions
scripts/
  build_zip.py         dist/IngeAnalisys.zip (una carpeta, __init__.py) + hash
  check_plugin.py      importa el plugin como IngeTrazo; comprueba la ficha
  make_screenshot.py   screenshots/ingeanalisys.jpg para el catálogo (<600 KB)
dist/
  IngeAnalisys.zip     el archivo que descarga el catálogo — lo genera
                       build_zip.py y se versiona a propósito (es lo que
                       señala la etiqueta)
```


## Pruebas

Aquí no hay un IngeTrazo que importar, así que `scripts/check_plugin.py`
sustituye el host (`core.mesh`, `core.history`, `tools.base`… por clases
falsas), carga el paquete **por ruta de archivo, como
`ingetrazo_plugin_<carpeta>`** — exactamente lo que hace
`core/extensions.py` — e importa todos los módulos de `tools/`:

```
python scripts/check_plugin.py                # todo
python scripts/check_plugin.py --no-import    # sin Qt ni numpy
```

También comprueba la ficha del catálogo contra las reglas de
`ingetrazo-extensions` (copiadas al script), que `__version__` y la ficha
lleven la misma versión, el ZIP del paquete (`dist/IngeAnalisys.zip` — una
carpeta con `__init__.py`, sin `__pycache__`, por debajo de 5 MB, SHA-256
igual al de la ficha; genéralo antes con `python scripts/build_zip.py`), la
imagen (por debajo de 600 KB) y la `LICENSE`, y ejercita los valores de
documento de una instalación antigua (`.vista` / `.clima` / `.contexto`). Un
import roto muestra el módulo y la excepción en vez de desaparecer en el menú
de Extensiones.

## Solución de problemas

- **Panel invisible**: `Extensiones ▸ Análisis de Sitio ▸ Mostrar panel`, el
  botón `⚙` de la barra, o la casilla `Análisis de Sitio` en **Ver ▸ Barras
  de herramientas** (para la propia barra). Si no aparece nada en absoluto,
  abre el terminal de IngeTrazo (ver abajo) o la consola y revisa
  `sys.modules`; la causa típica es un `ImportError` dentro de `tools/`, que
  aborta el `setup()` antes de crear cualquier widget.

  **Trampa de archivo renombrado**: `tools/pick_tool.py` debe tener ese
  nombre exacto. `pick_tools.py` (con "s" al final) produce
  `ImportError: cannot import name 'pick_tool'` y la extensión entera deja
  de cargar en silencio. La corrección es renombrar a `pick_tool.py`.

- **Idioma incorrecto**: verifica que cada `i18n/*.json` sea JSON válido.
  ```
  python -m json.tool IngeAnalisys/i18n/es.json > NUL
  ```
  (repite para `pt-BR`, `de`, `it`, `fr`, `zh-CN`, `ru`, `ja`).
  Un catálogo malformado hace que el plugin caiga a inglés en silencio.
  En la consola de IngeTrazo:
  ```python
  import sys, importlib
  pkg = next(k for k, m in sys.modules.items()
             if (getattr(m, "__file__", "") or "").replace("\\", "/")
                 .endswith("IngeAnalisys/__init__.py"))
  i18n = importlib.import_module(pkg + ".tools.i18n")
  i18n.set_language(None)
  print(i18n.debug_info())
  ```
  El plugin se carga en IngeTrazo con el nombre `ingetrazo_plugin_<carpeta>`
  (`ingetrazo_plugin_IngeAnalisys` a mano, `ingetrazo_plugin_ingeanalisys`
  desde el catálogo), así que `from IngeAnalisys import i18n` falla dentro de
  la consola — usa el fragmento de arriba.

- **Los iconos no aparecen**: la carpeta `icons/` debe estar al lado de
  `__init__.py` (raíz del paquete), **no** dentro de `tools/`.
  `tools/icons.py` calcula `_ROOT = os.path.dirname(_HERE)` y busca
  `icons/` desde ahí. Sin los SVG, los botones recurren a glifos Unicode —
  la barra sigue funcionando, pero con los iconos equivocados.

- **Iconos con el color equivocado**: los trazos siguen Preferencias ▸
  **Color de línea de los iconos** (Automática sigue el tema Claro/Oscuro) y
  el relleno de acento sigue **Color de acento**, ambos leídos de
  `views.theme`; si el host no los expone, valen los de reserva (gris oscuro
  y naranja de IngeTrazo). Los archivos SVG no se editan — `currentColor` y
  `__ACCENT__` se cambian al dibujar, así que un cambio de tema repinta la
  barra.

- **Los atajos no se disparan**: otra extensión o el host pueden tener el
  mismo `Shift+…`. Cambia el atajo en `tools/toolbar.py` (busca
  `shortcut="Shift+...`).

- **El panel flotante no aparece**: el panel **Análisis de Sitio** solo
  aparece cuando la casilla de la sección 12 está marcada; el panel
  **Radiación / Sombras** solo aparece cuando hay un mapa de radiación o de
  sombras visible **y** la casilla de la sección 11 está marcada. Los dos se
  pueden arrastrar con el ratón.

- **El mapa de radiación/sombras no aparece**: revisa el selector
  **Resultado en la vista** en la sección 11 (solo se muestra un mapa a la
  vez) y confirma que la capa `Solar Radiation` está visible.

- **La descarga de OSM falla**: Overpass limita el uso intenso. Espera un
  minuto o reduce el radio en la sección 7.

## Licencia

GPL-3.0-or-later, como IngeTrazo. Datos de edificios de contexto
© colaboradores de OpenStreetMap.

