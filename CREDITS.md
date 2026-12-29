# Credits — Site Analysis for IngeTrazo

This extension is **not** the original work of the maintainer of this fork.
It is a derivative work, and the credit belongs to the people below. Nothing
here is claimed as work from scratch.

| Layer | Author |
|---|---|
| The original IngeTrazo plugin `analisis_sitio` — its method and first implementation of everything: EPW climate, 3D solar diagram and real shadows, winds, OSM context, masses and lots with areas and ratios, radiation and shade-hour maps, annotations, PNG export | **not identified yet** — see below |
| The web app *Análisis de Sitio 3D* the extension comes from (method, panels, calculations, texts) | its own authors (likewise not identified) |
| Internationalisation of the original plugin — pt-BR, es, en, fr — and the repository this fork was taken from: <https://github.com/jufegofoto-cell/IngeAnalisys>; the same account registered the plugin in the IngeTrazo extension catalog (`extensions/analisis_sitio.toml`, `author = "Jufego"`) | **jufegofoto-cell** |
| This fork, 1.9.2 — nine language catalogs, layout in `tools/` + `i18n/` + `icons/`, one 19-button toolbar with SVG icons, draggable floating panels, fixes to shortcuts and dialog loading, packaging for the extension catalog | Ezequiel M. Rezende — <https://github.com/em-rezende> |

## Why the original author is "not identified yet"

On 2026-11, in
[issue #2](https://github.com/jufegofoto-cell/IngeAnalisys/issues/2) of the
repository this fork was taken from, the account jufegofoto-cell answered that
it is **not** the author of the site-analysis plugin: the base work — "the
EPW climate, the solar diagram, the radiation maps, the masses and the plots"
— "was created by someone else"; the plugin already existed in
Spanish/Portuguese, and its own contribution was only the internationalisation
(pt-BR, es, en, fr). The same answer asks to be credited *after* the original
author, as translator / i18n contributor, and suggests that, while the
original author is unknown, the credit be written as «original author of the
`analisis_sitio` plugin (IngeTrazo)».

No public record of that author's name was found: the entry
`extensions/analisis_sitio.toml` of
[ingetrazo-extensions](https://github.com/ingelibre/ingetrazo-extensions)
lists `author = "Jufego"` and points to the jufegofoto-cell repository, and
the commits of that repository are file uploads ("Add files via upload") with
no history before 2026-11. Until it is confirmed, the credit stays as
**«original author of the `analisis_sitio` plugin (IngeTrazo)»** and will be
corrected here, in the three READMEs and in the catalog entry as soon as
anyone knows (or remembers) who wrote it.

The original author was informed of these changes before anything was
published: <https://github.com/jufegofoto-cell/IngeAnalisys/issues/2>
(issue #2 of the original repository, with the detailed list of changes and
the question of how to be credited).

## Licence

GPL-3.0-or-later, as IngeTrazo and as the original extension; the full text is
in [`LICENSE`](LICENSE). Every file of `IngeAnalisys/` keeps its licence
notice and carries one line saying it was modified in 2026-11, as GPL-3.0
§5a asks. The extension keeps the name and the behaviour of the original: a
map of the site on the model itself, without touching IngeTrazo's core.

## What this fork changed (1.9.0 → 1.9.2)

1. **Complete internationalisation** — `pt-BR`, `es`, `en`, `de`, `it`, `fr`,
   `zh-CN`, `ru` and `ja` in `IngeAnalisys/i18n/*.json`: US-English keys
   (`en.json` is an empty object — the keys are the English strings), `tr()`,
   the language taken from IngeTrazo or from the system locale, and a fallback
   to English when a key is missing. The original catalogs were Spanish and
   Portuguese only.
2. **Code organised in folders** — `tools/` (16 modules), `i18n/`, `icons/`,
   with `__init__.py` and `setup(app)`, which is the layout
   [`docs/plugins.md`](https://github.com/ingelibre/ingetrazo/blob/main/docs/plugins.md)
   asks for. The flat `nucleo.py`, `datos.py`, `dibujo.py`, `panel.py`… of the
   original became `tools/core.py`, `tools/data.py`, `tools/drawing.py`,
   `tools/panel.py`…
3. **One unified toolbar with 19 buttons**, grouped by panel section, with SVG
   icons that follow the host's line colour and accent (`currentColor` and
   `__ACCENT__` replaced by `tools/icons.py`) and a single `refresh()`.
4. **Draggable floating panels** — information and conventions, and the colour
   scale of the radiation and shade maps (`FloatingBox` in `tools/drawing.py`).
5. **Fixes** — keyboard shortcuts that did not fire (or fired twice) and
   dialogs that failed to load. The code has been run and works: the package
   loads, the tab, the toolbar and the menus appear, and the document keeps its
   data.
6. **Packaging** — `catalog/ingeanalisys.toml`, `scripts/build_zip.py`,
   `scripts/check_plugin.py`, `scripts/make_screenshot.py` and the versioned
   `dist/IngeAnalisys.zip` for the extension catalog. Versions 1.9.1 and 1.9.2
   are described in [`CHANGELOG.md`](CHANGELOG.md).

## Compatibility with documents of the original

Values are written under the name of the folder the extension is installed
in, because that is how IngeTrazo keys an extension's data, and the names a
value used to have are still read — so a project of the original opens here
with its masses, radiation maps, pins, winds, EPW and view settings:

- `plugin_data["<key>.vista"]` / `.clima` / `.contexto` are read as
  `.view` / `.climate` / `.context`;
- the parameters of a mass or of a map are read from `group.ext["<key>"]`.

See `IngeAnalisys/tools/data.py` (`_LEGACY_KEYS`). Version 1.9.1 went back to
the modules of the build that runs, so the fallback that also read the values
stored under the *other* folder name (`IngeAnalisys` vs `ingeanalisys`) is
not part of the code: a document is read when it was saved under the name of
the folder the extension is installed in.

Version 1.9.2 brings the two draggable panels back — `FloatingBox` in
`tools/drawing.py`, shown by `tools/panel.py`, and the `rect` parameter of
`_notes()` / `_rad_legend()` — without that fallback: `tools/data.py` is
still the module of the build that runs.

## Contact

- Bugs of **this fork**: <https://github.com/em-rezende/IngeAnalisys/issues>
- The original extension: <https://github.com/jufegofoto-cell/IngeAnalisys>

---

## Español (resumen)

El plugin `analisis_sitio` original de IngeTrazo — su método y su primera
implementación (clima EPW, diagrama solar, sombras, vientos, contexto de
OpenStreetMap, masas y lotes, radiación y horas de sombra, anotaciones, PNG) —
**todavía no tiene autor identificado**: en la
[issue #2](https://github.com/jufegofoto-cell/IngeAnalisys/issues/2) la cuenta
**jufegofoto-cell** (<https://github.com/jufegofoto-cell/IngeAnalisys>) aclaró
que el trabajo de base «fue creado por otra persona» y que su aportación fue
solo la internacionalización (pt-BR, es, en, fr); esa misma cuenta registró el
plugin en el catálogo de extensiones (`extensions/analisis_sitio.toml`,
`author = "Jufego"`). Hasta que se confirme el nombre, el crédito se escribe
«autor original del plugin `analisis_sitio` (IngeTrazo)» y se corregirá cuando
se sepa. Este fork (**1.9.2**, Ezequiel M. Rezende,
<https://github.com/em-rezende>) añade nueve catálogos de idioma, el código en
carpetas (`tools/`, `i18n/`, `icons/`), una barra unificada de 19 botones,
paneles flotantes arrastrables, correcciones de atajos y de diálogos, y el
empaquetado para el catálogo. Licencia GPL-3.0-or-later. Los `.igz` hechos con
la versión original se abren igual: se siguen leyendo los nombres antiguos de
valor (`.vista` / `.clima` / `.contexto`) y de capa, y los datos van bajo la
clave del nombre de la carpeta instalada (`app.key`, `group.ext[<clave>]`).

## Português (resumo)

O plugin `analisis_sitio` original do IngeTrazo — o método e a primeira
implementação (clima EPW, diagrama solar, sombras, ventos, contexto do
OpenStreetMap, massas e lotes, radiação e horas de sombra, anotações, PNG) —
**ainda não tem autor identificado**: na
[issue #2](https://github.com/jufegofoto-cell/IngeAnalisys/issues/2) a conta
**jufegofoto-cell** (<https://github.com/jufegofoto-cell/IngeAnalisys>)
esclareceu que o trabalho de base «foi criado por outra pessoa» e que a sua
contribuição foi apenas a internacionalização (pt-BR, es, en, fr); essa mesma
conta registrou o plugin no catálogo de extensões
(`extensions/analisis_sitio.toml`, `author = "Jufego"`). Até que o nome se
confirme, o crédito fica como «autor original do plugin `analisis_sitio`
(IngeTrazo)» e será corrigido quando se souber. Este fork (**1.9.2**, Ezequiel
M. Rezende, <https://github.com/em-rezende>) acrescenta nove catálogos de
idioma, o código em pastas (`tools/`, `i18n/`, `icons/`), uma barra unificada
de 19 botões, painéis flutuantes arrastáveis, correções de atalhos e de
diálogos, e o empacotamento para o catálogo. Licença GPL-3.0-or-later.
Projetos `.igz` feitos na versão original continuam abrindo: os nomes antigos
de valor (`.vista` / `.clima` / `.contexto`) e de camada são lidos, e os dados
ficam sob a chave do nome da pasta instalada (`app.key`, `group.ext[<chave>]`).
