# Site Analysis — IngeTrazo extension

**Site Analysis for IngeTrazo**: 3D sun, real shadows, wind, EPW weather,
solar radiation, OpenStreetMap context, masses and lots with areas/ratios,
annotations, and PNG export — all on the model itself.

It is the web app *Análisis de Sitio 3D* turned into an extension, like a
SketchUp plugin: it does not modify the core, everything enters through
`setup(app)` (Extensions API 2).

![Site Analysis — dock and unified toolbar](screenshots/IngeAnalisys.png)

## Authorship and credits

**This repository is a fork, and the credit of the work is not the fork's.**
The chain is:

| Layer | Author |
|---|---|
| The original `analisis_sitio` plugin for IngeTrazo — its method and first implementation: EPW climate, the 3D solar diagram and real shadows, the winds, the OpenStreetMap context, the masses and lots with areas and ratios, the radiation and shade-hour maps, the annotations and the PNG export | **not identified yet** — see below |
| The web app *Análisis de Sitio 3D* the plugin comes from | its authors (likewise not identified) |
| Internationalisation of the original plugin — pt-BR, es, en, fr — and the repository this fork was taken from: [github.com/jufegofoto-cell/IngeAnalisys](https://github.com/jufegofoto-cell/IngeAnalisys) (the account that also registered the plugin in the IngeTrazo extension catalog) | **jufegofoto-cell** |
| This fork, **1.9.2** — the modifications listed below | Ezequiel M. Rezende, [@em-rezende](https://github.com/em-rezende) |

**Who wrote the original plugin.** On 2026-11, in
[issue #2](https://github.com/jufegofoto-cell/IngeAnalisys/issues/2) of that
repository, jufegofoto-cell stated that the base work — the EPW climate, the
solar diagram, the radiation maps, the masses and the lots — *"was created by
someone else"*, that the plugin already existed in Spanish/Portuguese, and
that their own contribution was only the internationalisation (pt-BR, es, en,
fr). No public record of that author's name was found: the entry
`extensions/analisis_sitio.toml` of
[ingetrazo-extensions](https://github.com/ingelibre/ingetrazo-extensions)
lists `author = "Jufego"`. Until it is confirmed, the credit stays as
**«original author of the `analisis_sitio` plugin (IngeTrazo)»** — if you wrote
it, or know who did, please open an issue and it will be corrected here and in
[`CREDITS.md`](CREDITS.md).

What this fork (**1.9.2**) adds:

- nine language catalogs — pt-BR, es, en, de, it, fr, zh-CN, ru, ja
  (`IngeAnalisys/i18n/`);
- the code organised in folders — `tools/`, `i18n/`, `icons/`, one package with
  `__init__.py` and `setup(app)`;
- one unified toolbar with 19 buttons and SVG icons that follow the theme
  (`tools/toolbar.py`);
- draggable floating panels: information and conventions, and the colour scale
  of the radiation and shade maps;
- fixes to keyboard shortcuts and to dialog loading, and the packaging for the
  extension catalog (`catalog/`, `dist/`, `scripts/`);
- **1.9.1** put five modules back to the build that runs, and **1.9.2** brought
  the two draggable panels back — see [`CHANGELOG.md`](CHANGELOG.md).

Details of every change and the licence notice: [`CREDITS.md`](CREDITS.md).
Projects saved with the same install name open the same way: the old value
names (`.vista` / `.clima` / `.contexto`) and the Spanish/Portuguese layer
names are still read (see [Document data](#document-data)).

## Installation

**From the catalog** (the easy way): **Extensions ▸ Manage extensions…**,
find «Site Analysis», install and restart. The manager downloads
`dist/IngeAnalisys.zip`, checks its SHA-256 and unpacks it as
`plugins/ingeanalisys/` for you.

**By hand**, from this repository or from `dist/IngeAnalisys.zip`:

1. In IngeTrazo: **Extensions ▸ Open plugins folder**
   (Windows `%APPDATA%\ingetrazo\plugins\`, Linux/macOS `~/.local/share/ingetrazo/plugins/`).
2. Copy **only** the `IngeAnalisys` folder (or unzip `IngeAnalisys.zip`
   inside the plugins folder). The path must be
   `plugins/IngeAnalisys/__init__.py`: a plugin is a Python package, and a
   folder holding another folder is not one — IngeTrazo says so in the
   menu instead of loading it.
3. Restart IngeTrazo. The **Site Analysis** tab appears in the side shelf,
   the **Extensions ▸ Site Analysis** submenu is created, and one
   horizontal toolbar (**Site Analysis**) is added.

Requirements: IngeTrazo ≥ 0.6.1 (extensions API 2). No extra dependencies
(PySide6 + NumPy, already bundled).

Both routes install the same code: the plugin is a package folder with
`setup(app)` and no module-level `Tool` subclass (the one-click pick tool is
built inside a function, `tools/pick_tool.py`), so nothing is added to the
drawing tools and no extra entry appears in the Extensions menu.

The document data, however, is keyed by the name the folder is installed
under (`app.key`): a project saved with `plugins/IngeAnalisys/` is read by
that install, and one saved with the catalog's `plugins/ingeanalisys/` by that
one. What is read either way are the old value names
(`.vista` / `.clima` / `.contexto`) and the Spanish/Portuguese layer names
(`Masas`, `Lotes`, `Contexto OSM`, `Radiación solar`) — `tools/data.py`
(`_LEGACY_KEYS`) and `tools/i18n.migrate_layers()`.

## Publishing it in the extension catalog

`catalog/ingeanalisys.toml` holds the entry for
[`ingetrazo-extensions`](https://github.com/ingelibre/ingetrazo-extensions):
name, summary and licence in Spanish/English/Portuguese, the download
address (`…/v1.9.2/dist/IngeAnalisys.zip`) and the SHA-256 of that exact
file.

1. `python scripts/build_zip.py --update-catalog` — builds
   `dist/IngeAnalisys.zip` (one folder, `__init__.py` inside) and writes its
   version and hash into the entry.
2. `python scripts/check_plugin.py` — imports the package the way IngeTrazo
   does, then checks the entry, the ZIP and the picture against the rules of
   that repository.
3. Commit, tag (`v1.9.2`) and push. The tag is part of the download address:
   what a reviewer reads must not change afterwards.
4. In `ingetrazo-extensions`, create `extensions/ingeanalisys.toml` with the
   content of `catalog/ingeanalisys.toml` and upload
   `screenshots/ingeanalisys.jpg` (made by `python scripts/make_screenshot.py`,
   under 600 KB). Open the pull request.

A new version is a new tag, a new ZIP and an entry with `version`,
`download` and `sha256` updated — nothing else. A ready-to-run checklist
(in Portuguese, with the commands and the browser route):
[`SUBIR_GITHUB.md`](SUBIR_GITHUB.md).

## Languages

The extension ships with **English** (built-in keys), **Portuguese
(Brazil)**, **Spanish**, **German**, **Italian**, **French**, **Chinese
(Simplified)**, **Russian** and **Japanese** catalogs under
`IngeAnalisys/i18n/` (`pt-BR.json`, `es.json`, `de.json`, `it.json`,
`fr.json`, `zh-CN.json`, `ru.json`, `ja.json`). The keys are the English
strings themselves, so `en.json` is an empty object (`{}`) and English always
works, with or without a catalog. The language is resolved in this order:

1. `i18n.set_language(<explicit>)` — highest priority.
2. IngeTrazo's `core.i18n.current_language()` (or `app.settings["language"]`
   when the host exposes it).
3. OS locale via `QLocale.system()`:

   - `pt*` → `pt-BR`
   - `es*` → `es`
   - `de*` → `de`
   - `it*` → `it`
   - `fr*` → `fr`
   - `zh*` → `zh-CN`
   - `ru*` → `ru`
   - `ja*` → `ja`
   - anything else → `en`

   Regional variants are normalised to those codes (for instance `pt-PT` →
   `pt-BR`, `es-AR` / `es-MX` → `es`, `de-AT` / `de-CH` → `de`, `zh-TW` /
   `zh-HK` → `zh-CN`); the table of aliases is `_ALIASES` in
   `tools/i18n.py`.

Missing keys fall back to the English string, so a partial translation never
breaks the UI. To change the language at runtime:

```python
import importlib, sys
# The host loads the package by path, as ingetrazo_plugin_<folder>: the name
# depends on the folder (IngeAnalisys by hand, ingeanalisys from the catalog).
pkg = next(k for k, m in sys.modules.items()
          if (getattr(m, "__file__", "") or "").replace("\\", "/")
              .endswith("/IngeAnalisys/__init__.py")
          or (getattr(m, "__file__", "") or "").replace("\\", "/")
              .endswith("/ingeanalisys/__init__.py"))
i18n = importlib.import_module(pkg + ".tools.i18n")
i18n.set_language("pt-BR")          # or "es", "de", "it", "fr",
                                    # "zh-CN", "ru", "ja", "en"
```

Then rebuild the panel/dock (reloading the extension) so labels created at
build time pick up the new language. On the next launch, the language is
re-detected from the host / OS locale; `set_language(...)` is not persisted
in the document.

## The panel, section by section

The side tab follows the same order as the web app. Each section is
collapsible; the number in the title matches the tab order.

### 1 · ☁ Load EPW file

- **Open EPW file…** — reads the file (UTF-8 or Latin-1) and stores a
  compact, rounded copy in the `.igz` (`≈ 400 kB`). The original EPW is not
  needed to reopen the document. The file dialog starts in the user's
  **Downloads** folder.
- **Hint** — while no EPW is loaded, the panel says where to get free files
  (`climate.onebuilding.org`, `energyplus.net/weather`) and that the EPW is
  saved inside the `.igz`.
- **Use the EPW location for the site** — when checked, the EPW coordinates
  and time zone become the project location (IngeTrazo's `scene.georef`).
- **Analysis period** — month range (`m0`–`m1`) and hour range (`h0`–`h1`).
  Periods can wrap the year (Nov → Feb) or the night (20 → 6).
- **Statistics** for the period: hours, mean T (with min–max), mean RH,
  mean wind, calms, and the three dominant sectors (non-adjacent).
- **Remove EPW** — clears the stored climate. One undo step.

### 2 · ◉ Location

- **Search address or paste «lat, lon»** — geocodes with the IngeTrazo
  geocoder, or accepts `lat, lon` typed directly.
- **Pick on the map…** — opens IngeTrazo's location picker on the current
  basemap.
- **Latitude / Longitude / Apply coordinates** — set the datum manually.
- **Time zone** — `Automatic (by longitude)` or a fixed UTC offset.
- **Name** — free-form site name; used in exports and the info panel.

Moving the site when the project already has a location asks for
confirmation: the origin moves to the new point and the geometry keeps its
local coordinates.

### 3 · ➤ Project north

- **Dial + numeric angle (clockwise from +Y)** — where geographic north lies
  in the model. Rotates the sun, the solar diagram, the basemap and the 3D
  terrain; **the geometry does not move**.
- **0° / −15° / +15°** — quick nudges.
- **From selected edge (points to north)** — two ways to use it:
  - **Panel**: select a single model edge (drawn south → north) and click
    the button in the panel. The angle is computed immediately.
  - **Toolbar (`➤`)**: click the button, then click the edge directly in
    the 3D view. The plugin watches the selection for ~150 ms and applies
    the north as soon as exactly one edge is selected.

### 4 · ☀ Date, hour and shadows

The date and hour here are the **real ones** used by IngeTrazo's shadows:
moving them moves the model's shadows, and moving the shadows (from the
Shadows panel) moves this panel. A single truth.

- **Date** slider (1–365) and **Time** slider (0–24 in 15-minute steps).
- **March / June / September / December** buttons: jump to the equinoxes and
  solstices.
- **▶ Animate sun path / ■ Stop** — sweeps the day at 0.25 h per frame. The
  sweep also drives the real shadows; you can stop it from the panel or the
  toolbar.
- **Cast shadows (real sun)** — toggles `scene.shadows.enabled` (same action
  as IngeTrazo's Shadows toolbar button).
- **Darkness** — shadow darkness (0–100 %).
- **Sun info** — altitude, azimuth, sunrise/sunset, sun hours today, and
  weather at the current hour (from the EPW, if any).

#### Solar diagram (subsection)

- **Show solar diagram** — master on/off for the 3D diagram in the view.
- **Diagram radius** and **Center (X, Y, Z)** — geometry of the sky dome.
  **Pick center…** runs a one-click tool to place it; **Origin** resets to
  (0, 0, 0).
- **Paths (21st of each month)** — checkboxes for each month to draw.
- **Yearly band (solstice to solstice)**, **Hourly analemmas**,
  **Path for the selected day**, **Hour and month labels**,
  **Sun ray to the center** — toggles.
- **Diagram / Sun** color buttons.

### 5 · ≋ Winds

- **Wind rose** — EPW-based, 16 sectors × 5 speed ranges. The period is the
  one set in section 1. Colors: **Amber / Blue / Teal / Green / Purple /
  Red / Gray / Custom**. The **Calm → strong** two-color swatch only applies
  to the `Custom` palette.
- **3D ground wind rose (needs EPW)** — draws the same rose on the ground.
  Has **opacity** and **size (× R)**.
- **Hourly wind arrow (EPW, blue)** — shows the wind at the current hour of
  section 4.
- **Wind arrows / Animate flow** — draws the wind table arrows; `Animate`
  makes the ribbon pulse.
- **Directions table** — one row per arrow: on/off, label, direction
  (where the wind comes from), speed (m/s), color. Double-click the color
  to change it. **+ Add** / **Remove**.
- **Apply dominant winds (EPW)** — replaces the table with the three
  dominant sectors from the EPW (also available on the toolbar as `◑`).

### 6 · ☵ Climate data

- **Monthly temperature and relative humidity** chart from the EPW (whole
  year, regardless of the analysis period).
- **Save charts (PNG)…** — saves the wind rose and the monthly chart to
  disk. The dialog starts in the user's **Documents** folder with the name
  `climate.png`, producing `<stem>_rose.png` and `<stem>_months.png`.

### 7 · ▦ Basemap and context

**Basemap** (this is IngeTrazo's own basemap layer):

- **Map source** — presets plus **Custom tile URL (XYZ)…**
- **URL** — only shown when `Custom` is selected. Must contain `{z}`,
  `{x}`, `{y}`.
- **Extent** (m) and **Zoom** (`Automatic` or fixed).
- **Download basemap**.
- **Show map** and **Opacity** — they act on the live tile layer.

**Context buildings (OpenStreetMap)**:

- **Radius** and **Default height** — Overpass query parameters.
- **Seat on the 3D terrain (if any)** — when IngeTrazo's terrain is on, each
  building sits on the lowest terrain height under its footprint.
- **Load 3D buildings** — runs the Overpass download in a background thread;
  the main thread only touches the document when the reply arrives.
- **Show buildings** — hides/shows the context group (locked layer
  `OSM Context`; the layer keeps the canonical English name in the document
  and is displayed translated).
- **Color** and **Opacity** — restyle the group without rebuilding it.
- **Height scale** — multiplies every building height (`×`). Applies on
  **Apply**.
- **Edit buildings: click in the view** — turns `Select` clicks on context
  buildings into selection. The **Building** panel below shows the picked
  building's name and lets you change **Height** and **Base**, **Hide** it,
  or **Show hidden** for all.
- **Remove context** — deletes the OSM group (one undo step).

### 8 · ⬛ Masses and lots

A **mass** is a normal model group that remembers its footprint, height,
base and kind in `group.ext[<key>]`, where `<key>` is the name the extension
folder is installed under (`app.key`). It moves, rotates, paints, exports to
OBJ/SKP/IFC like any other group, and **casts shadow**. A **lot** is the same
but without height (flat footprint with area).

- **⬛ Mass from selection** / **▬ Lot from selection** — convert the
  selected horizontal face(s) into masses/lots. The face becomes the base
  and is removed from the loose model (one undo step).
- **Initial height** and **Floor height** — defaults used when creating new
  masses.
- **Masses list** — one row per mass/lot with its type, height, floors and
  area. Selecting a row opens the properties below.
- **Properties**: **Name**, **Type** (Mass / Lot), **Height**, **Floors**
  (recomputes height from floor height), **Base elevation**, **Color**,
  **Opacity**.
- **Stats**: footprint area, perimeter, volume, gross floor area (with
  floor count), top elevation.
- **⟲ 15° / ⟳ 15° / Duplicate / Select / Delete** — one-shot operations.
- **Summary** below the list shows totals: number of masses, total
  footprint, gross floor area, volume, lot area, floor-area ratio, building
  ratio.

### 9 · ⌖ Annotations

- **Search icon** — filters the icon list by English or translated name.
- **Icon list** — click to choose the icon for the next annotation.
- **⌖ Point (click in the view)** — pick tool, plain dot.
- **★ With the selected icon** — pick tool, uses the chosen icon.
- **Annotations list** — one row per annotation.
- **Text** — label. **Use selected icon** / **Remove icon** / **Delete**.
- **Annotation style**: **Icon · Text · Line** colors, **Circular
  background / label**, **Size**, **Height**, **Leader line to the
  ground**, **Show text**. **Apply style to all** clears per-pin overrides
  so every annotation uses the current style.
- With the Select tool, clicking an annotation selects it; **Del** removes
  it.

### 10 · ◐ Visualization

- **Show analysis in the view** — master on/off (`view["on"]`).
- **Compass and degrees** — draw the graduated compass.
- **Rings** — count, step, color.
- **Label scale** — size multiplier for all on-canvas labels.
- **Conventions** — live legend of everything currently visible in the
  view (symbol + name; values live in their sections).
- **Views** — **Top**, **Iso SE/SW/NE/NW**, **Aerial**, **From the sun**,
  **Fit**, **Persp./Paral.**

### 11 · ☀ Solar radiation and shadows

Both computations run on the model itself and leave a colored group in the
view, in the `Solar Radiation` layer (canonical name in the document; the
layer label is displayed translated). **Only one map is shown at a time** —
section 11's **Result in the view** dropdown switches between them (it lists
`None` plus the maps that already exist: *Solar radiation map* and *Shadow
study (shade hours)*), and **Remove the displayed result** deletes the map
group in one undo step.

**Common inputs (both studies)**:

- **Surfaces** — Whole model (excluding OSM context) / Masses and lots /
  Selection (faces or groups) / Ground only.
- **Resolution** — Per surface (one color per face), or 2 / 1 / 0.5 m grid.
- **Surrounding ground** with margin — adds a square ground mesh under the
  model (trimmed below building bases and lots).

**Incident solar radiation**:

- **Period** — Day in section 4 / One month / Analysis period (section 1) /
  Full year.
- **Ground albedo** — 0 … 0.9.
- **☀ Compute radiation** — run the computation.
- Method: **direct** (ray-traced against all visible geometry, including
  the OSM context) + **isotropic diffuse** (from the real sky view, using
  Tregenza's 145 patches) + **ground reflection** (albedo). Weather from
  the EPW; if none is loaded, a theoretical clear sky is used and the
  hint below the button says so.
- **Result**: kWh/m², with a **floating color-scale panel** (draggable, see
  below) that can be toggled with
  `Show floating scale panel (radiation / shadows)`.
- **Colors**: Ecotect / Grays / Thermal.
- **Automatic scale (min–max)** or **Minimum / Maximum** set by hand.

**Shadow study**:

- **From / To** and **Interval** (15 / 20 / 30 / 60 min). Defaults to the
  day of section 4.
- **◑ Compute shadow study** — run it.
- Each cell accumulates the **hours in shadow** at each sampled sun
  position (both cast and self shadow).
- **Show**: **Shade hours** or **Sun hours (insolation)**. Colors stay per
  point when switching between the two — only the labels change.
- **Colors**: Grays (white = sun, black = shadow), **Ecotect by hours**
  (one class per hour, yellow = sun → navy = shadow), Thermal.

Both maps are **locked groups in the `Solar Radiation` layer**: they save
to the `.igz`, are removed in one undo step, and never interfere with
selection.

### 12 · ⇩ Export image

- **Resolution** — FHD / 2K / 4K / 5K.
- **Export image (PNG)…** — saves the current view with the whole analysis
  on top, including the info panel and the radiation/shadow scale when they
  are on (see [Floating panels](#floating-panels)). The dialog starts in the
  user's **Documents** folder with the name `<site_name>_analysis.png`, where
  every character that is not a letter or a digit becomes `_`
  (`tools/panel.py`, `_stem()`), or `site_analysis.png` when the site has no
  name.
- **Panel title** and **Position** (TR / TL / BR / BL) — the title of the info
  panel and the corner it takes **in the exported image**; on screen both
  panels are dragged with the mouse (next section).
- **Show floating info and conventions panel** — toggles the panel. It is
  **hidden at startup**: it is a session setting, not a document setting
  (a `.igz` does not turn it back on).

## Floating panels

The extension shows two **draggable** boxes on top of the 3D view
(`FloatingBox` in `tools/drawing.py` — a transparent widget with its own
`paintEvent`; the drawing itself is `Overlay._notes()` and
`Overlay._rad_legend()`, which now receive the rectangle of the widget instead
of the whole viewport):

- **Site Analysis** — the info and conventions panel, toggled by the checkbox
  **Show floating info and conventions panel** in section 12 (or `Shift+I`).
  It shows the site, date, hour, sun, current weather, a live legend of
  everything visible, and the mean climate of the analysis period. It is
  **hidden at startup**: the on/off is a session setting
  (`sitio.show_notes`), so a `.igz` does not turn it back on. It starts at the
  top-left corner and keeps that corner when the viewport is resized.
- **Radiation / Shadows** — the colour scale of the radiation or shadow map
  currently displayed, toggled by **Show floating scale panel (radiation /
  shadows)** in section 11. It only appears when there is a visible map *and*
  that checkbox is checked, and it starts at the top-right corner.

Both can be dragged with the mouse to anywhere over the view. Their on-screen
position is a session setting, not a document value: what the `.igz` keeps is
the info panel's title (`view.notes_title`), the corner used by the export
(`view.notes_corner`) and the scale checkbox (`rad.legend`).

**PNG export.** `Overlay.draw(..., export=True)` draws both boxes itself, so
an exported image always carries them: the info panel in the corner chosen in
**Position** of section 12 and the colour scale at the top-right (moved below
or beside the info panel if they would overlap), whatever their position on
screen.

## Toolbar

One horizontal toolbar (**Site Analysis**) is created at `setup()`. It is
`Movable` and `Floatable`, has a distinct `objectName`
(`analisis_sitio_toolbar`: the host can save/restore its position, and a new
`setup()` replaces the bar instead of adding another one), and can be hidden
through the native **View ▸ Toolbars** menu.

Every button uses **one SVG file from `icons/`** — there are no `_light`
variants. The files carry two tokens, `currentColor` for the strokes and
`__ACCENT__` for the accent fill, and `tools/icons.py` replaces them in the
SVG text with IngeTrazo's line colour (`views.theme.icon_ink()`,
Preferences ▸ **Icon line colour**) and accent (`views.theme.accent_color()`,
Preferences ▸ General ▸ **Accent colour**) before building the
`QSvgRenderer`; renderers are cached by `(file, ink, accent)`, so a theme or
accent change is just another renderer. The icons reach Qt as a `QIconEngine`:
they follow the device pixel ratio (crisp at 125 / 150 / 200 %) and the host's
toolbar icon size (`views.icons.toolbar_icon_px()` — 20 / 24 / 32 / 40 px,
Preferences ▸ General ▸ **Toolbar icons**). A palette, style or icon-size
change repaints the buttons (`refresh_icons()`). If an SVG is missing, the
button falls back to a Unicode glyph so nothing breaks. A few files keep
colours of their own (`epw.svg`, `wind.svg`).

The buttons are grouped exactly in the same order as the panel sections
(1 to 12), with a separator before the panel on/off button at the end.

| Section | Icon | Tooltip | Action | Shortcut |
|---|---|---|---|---|
| 1  | <img src="IngeAnalisys/icons/epw.svg" width="22">        | Open EPW…                       | `panel._on_open_epw()`            | `Shift+Y`     |
| 2  | <img src="IngeAnalisys/icons/pin.svg" width="22">        | Pick location on the map…       | `panel._on_pick_map()`            | `Shift+K`     |
| 3  | <img src="IngeAnalisys/icons/north.svg" width="22">      | Set north from selected edge    | `panel._on_pick_north_edge()`     | `Shift+C`     |
| 4  | <img src="IngeAnalisys/icons/eye.svg" width="22">        | Show / hide analysis            | `act.toggle_analysis(sitio)`      | `Shift+H`     |
| 4  | <img src="IngeAnalisys/icons/play.svg" width="22">       | Animate the sun path            | `panel._on_anim()`                | `Shift+Space` |
| 5  | <img src="IngeAnalisys/icons/wind.svg" width="22">       | Apply dominant winds (EPW)      | `panel._on_dominant()`            | `Shift+W`     |
| 6  | <img src="IngeAnalisys/icons/chart.svg" width="22">      | Save climate charts (PNG)…      | `panel._on_save_charts()`         | `Shift+G`     |
| 7  | <img src="IngeAnalisys/icons/basemap.svg" width="22">    | Download basemap                | `panel._on_basemap()`             | `Shift+B`     |
| 7  | <img src="IngeAnalisys/icons/osm.svg" width="22">        | Load OSM buildings              | `panel._on_osm()`                 | `Shift+O`     |
| 7  | <img src="IngeAnalisys/icons/osm_off.svg" width="22">    | Remove OSM context              | `act.set_context(sitio, None, …)` | `Shift+Delete`|
| 8  | <img src="IngeAnalisys/icons/mass.svg" width="22">       | Mass from selected faces        | `panel._make_masses("mass")`      | `Shift+M`     |
| 8  | <img src="IngeAnalisys/icons/lot.svg" width="22">        | Lot from selected faces         | `panel._make_masses("lot")`       | `Shift+L`     |
| 9  | <img src="IngeAnalisys/icons/star.svg" width="22">       | Annotate with the selected icon | `panel._place_pin(True)`          | `Shift+A`     |
| 10 | <img src="IngeAnalisys/icons/view_top.svg" width="22">   | Top view                        | `panel.set_view("top")`           | `Shift+5`     |
| 10 | <img src="IngeAnalisys/icons/fit.svg" width="22">        | Fit to site                     | `panel.set_view("fit")`           | `Shift+0`     |
| 11 | <img src="IngeAnalisys/icons/sun.svg" width="22">        | Compute radiation               | `panel._on_rad()`                 | `Shift+R`     |
| 12 | <img src="IngeAnalisys/icons/export.svg" width="22">     | Export PNG…                     | `panel._on_png()`                 | `Shift+E`     |
| 12 | <img src="IngeAnalisys/icons/info.svg" width="22">       | Show / hide the info and conventions panel | `panel._on_notes(checked)` | `Shift+I`     |
| —  | <img src="IngeAnalisys/icons/panel.svg" width="22">      | Show / hide the analysis panel  | `app.show_panel(dock)` / `dock.hide()` | `Shift+P` |


`👁`, `▶`, `🎛` and `⚙` are **checkable** and stay in sync with the
document (`view["on"]`), the sun animation timer (`sitio.animating_sun`),
the info panel (`sitio.show_notes`) and the dock's visibility. The sync is
done from `panel.refresh()`, so any path that refreshes the panel (document
change, user interaction, menu action) also refreshes the toolbar.

### Customizing the toolbar

- **Add an action**: in `tools/toolbar.py`, add one `_add(...)` call in
  `build()` and drop the SVG in `icons/`. The call takes the Unicode fallback
  glyph, the SVG name, the tooltip (translated through `tr()`), the slot, the
  shortcut and the `checkable` / `checked` flags. Buttons must call `panel.*`
  or `actions.*` — never contain business logic. New tooltips must be added to
  every catalog under `i18n/`.
- **Remove a button**: delete the matching `_add(...)` call.
- **Persist state**: the toolbar has an `objectName`; if the host calls
  `QMainWindow.saveState()/restoreState()`, its position (and visibility)
  is restored on restart.
- **Reload**: `register()` looks for a toolbar with the same `objectName` in
  the window and removes it before building a new one, so re-running `setup()`
  never leaves two bars behind.

## Where dialogs start

To avoid opening at the IngeTrazo installation folder, the file dialogs
start in user folders:

- **Open EPW…** → the **Downloads** folder.
- **Save charts (PNG)…** → the **Documents** folder, suggested name
  `climate.png`.
- **Export image (PNG)…** → the **Documents** folder, suggested name
  `<site_name>_analysis.png` (or `site_analysis.png`).

You can always navigate elsewhere from inside the dialog.

## Document data

`<key>` is the name of the folder the extension is installed in
(`IngeAnalisys` by hand, `ingeanalisys` from the catalog) — it is what IngeTrazo
returns as `app.key`. Under that key the document keeps:

| Value | Where |
|---|---|
| Pins and winds, with undo | `plugin_data[<key>]` (`app.set_document_data`) |
| Visualization settings | `plugin_data[<key>.view]` |
| The compact EPW (`≈ 400 kB`) | `plugin_data[<key>.climate]` |
| The OpenStreetMap buildings | `plugin_data[<key>.context]` |
| Parameters of a mass, a lot, a map group or the context group | `group.ext[<key>]` |

Old documents that still use the previous value names
(`.vista` / `.clima` / `.contexto`) are read transparently
(`tools/data.py`, `_LEGACY_KEYS`) and written back under the current names.
The layers are created with the canonical English names — `Masses`, `Lots`,
`OSM Context`, `Solar Radiation` — and displayed translated
(`tools/i18n.translate_layer()`), so a document is language-neutral; the
Spanish/Portuguese layer names of older documents (`Masas`, `Lotes`,
`Contexto OSM`, `Radiación solar`) are renamed on `setup()` by
`tools/i18n.migrate_layers()`.

The *other* install folder name is not a fallback: values are read under the
folder the extension is installed in, so a project saved while the folder was
called `IngeAnalisys` is read by an install with that name, and one saved by
the catalog's `plugins/ingeanalisys/` by that one (see
[`CHANGELOG.md`](CHANGELOG.md), 1.9.1).

## Differences from the web app

- **Import** (OBJ/DXF), **modeling** and **OBJ export** are IngeTrazo's
  job; the extension works on the current model.
- **Basemap tone (light/dark)** and **recolor of green areas** do not
  apply: the map is IngeTrazo's basemap layer (it does have opacity).
- **Icon library** uses Unicode glyphs for annotations. On systems without
  an emoji font the annotation draws a colored dot instead of the missing
  glyph. The **toolbar** uses SVG icons from `icons/`.
- **Annotations are always upright** (the "on the ground" option from the
  web app is gone).
- **Extra**: one unified toolbar with 19 buttons (the web app has none),
  and two draggable floating panels.

## Known limitations

- Annotations are always drawn facing the viewer; the web app's "on the
  ground" option does not exist here.
- The basemap's light/dark tone is IngeTrazo's; only its opacity is
  adjustable from this extension.
- Icon glyphs in annotations depend on the fonts installed on the system.
  If a glyph is missing, a colored dot is drawn instead.
- Some keyboard shortcuts may collide with other extensions or with the
  host. All shortcuts live in `tools/toolbar.py` and can be changed
  freely.
- Four status messages of section 3 (the «north from the selected edge»
  buttons and their tooltip) are still written straight in Portuguese in
  `tools/panel.py` and have no entry in the catalogs yet, so they read the
  same in every language.
- A few icon files keep fixed colours (`epw.svg`, `wind.svg`) instead of
  following the theme's line colour and accent.

## File structure

```
IngeAnalisys/            the plugin itself — the folder IngeTrazo installs
  __init__.py          setup(app): i18n, panel, dock, overlay, pickables,
                       menus, context menu, outliner, toolbar
  tools/
    __init__.py        package marker
    actions.py         GUI-free operations (used by panel, menus, tests)
    charts.py          wind rose and monthly climate
    climate.py         EPW, statistics, rose, OKLab palettes
    core.py            controller: site, hour (= shadows), climate, animation
    data.py            document values + undo step; label helpers
    drawing.py         everything drawn over the view + FloatingBox
    export.py          PNG image and climate charts
    geometry.py        prisms, masses, context; canonical layer names
    i18n.py            tr(), set_language(), translate_layer(), migrate_layers()
                       (catalogs live in <package>/i18n/, one level up)
    icons.py           theme-aware SVG loader: currentColor / __ACCENT__ are
                       replaced with the host ink / accent, through a
                       QIconEngine that follows the device pixel ratio
                       (SVGs live in <package>/icons/, one level up)
    osm.py             Overpass download in a background thread
    panel.py           the side tab (sections 1–12)
    pick_tool.py       one-click tool with inferences
    radiation.py       incident radiation and shade hours (ray tracing)
    solar.py           paths, analemmas, band, sunrise/sunset
    toolbar.py         unified toolbar (19 buttons)
  i18n/
    en.json            English — an empty object ({}): the keys are the strings
    pt-BR.json         Portuguese (Brazil)
    es.json            Spanish
    de.json            German
    it.json            Italian
    fr.json            French
    zh-CN.json         Chinese (Simplified)
    ru.json            Russian
    ja.json            Japanese
  icons/               one SVG per action, no _light variants: the strokes use
                       currentColor and the accent fill __ACCENT__, replaced at
                       run time with the theme's ink and accent
    basemap.svg  chart.svg  epw.svg  export.svg  eye.svg  fit.svg  info.svg
    lot.svg  mass.svg  north.svg  osm.svg  osm_off.svg  panel.svg  pin.svg
    play.svg  star.svg  sun.svg  sun_center.svg  view_top.svg  wind.svg
catalog/
  ingeanalisys.toml    the entry to copy into ingetrazo-extensions
scripts/
  build_zip.py         dist/IngeAnalisys.zip (one folder, __init__.py) + hash
  check_plugin.py      imports the plugin as IngeTrazo does; checks the entry
  make_screenshot.py   screenshots/ingeanalisys.jpg for the catalog (<600 KB)
dist/
  IngeAnalisys.zip     the file the catalog downloads — built by build_zip.py
                       and versioned on purpose (it is what the tag points at)
```

## Testing

There is no IngeTrazo here to import, so `scripts/check_plugin.py` stubs the
host (`core.mesh`, `core.history`, `tools.base`… with dummy classes), loads
the package **by file path under `ingetrazo_plugin_<folder>`** — exactly what
`core/extensions.py` does — and imports every module of `tools/`:

```
python scripts/check_plugin.py                # everything
python scripts/check_plugin.py --no-import    # no Qt or numpy needed
```

It also checks the catalog entry against the rules of `ingetrazo-extensions`
(copied into the script), the version agreement between `__version__` and the
entry, the package ZIP (`dist/IngeAnalisys.zip` — one folder with
`__init__.py`, no `__pycache__`, under 5 MB, SHA-256 equal to the entry; build
it first with `python scripts/build_zip.py`), the screenshot (under 600 KB)
and the `LICENSE`, and it exercises the document values of an older install
(`.vista` / `.clima` / `.contexto`). A failing import prints the module and
the exception instead of disappearing into the Extensions menu.

## Troubleshooting

- **Panel invisible**: `Extensions ▸ Site Analysis ▸ Show panel`, the
  `⚙` button of the toolbar, or the `Site Analysis` checkbox in
  **View ▸ Toolbars** for the toolbar itself. If nothing at all appears,
  open the IngeTrazo terminal (see below) or the console and check
  `sys.modules`; the typical cause is an `ImportError` inside `tools/`,
  which aborts `setup()` before any widget is created.

  **Renamed file trap**: `tools/pick_tool.py` must have that exact name.
  `pick_tools.py` (with a trailing "s") produces
  `ImportError: cannot import name 'pick_tool'` and the whole extension
  silently fails to load. The fix is to rename it back to
  `pick_tool.py`.

- **Wrong language**: check that every `i18n/*.json` is valid JSON.
  ```
  python -m json.tool IngeAnalisys/i18n/pt-BR.json > NUL
  ```
  (repeat for `es`, `de`, `it`, `fr`, `zh-CN`, `ru`, `ja`).
  A malformed catalog makes the plugin fall back to English silently.
  In the IngeTrazo console:
  ```python
  import sys, importlib
  pkg = next(k for k, m in sys.modules.items()
             if (getattr(m, "__file__", "") or "").replace("\\", "/")
                 .endswith("IngeAnalisys/__init__.py"))
  i18n = importlib.import_module(pkg + ".tools.i18n")
  i18n.set_language(None)
  print(i18n.debug_info())
  ```
  The plugin is loaded by IngeTrazo under the name
  `ingetrazo_plugin_<folder>` (`ingetrazo_plugin_IngeAnalisys` by hand,
  `ingetrazo_plugin_ingeanalisys` from the catalog), so
  `from IngeAnalisys import i18n` will fail inside the console — use the
  snippet above instead.

- **Icons not showing**: `icons/` must be next to `__init__.py` (the
  package root), not inside `tools/`. `tools/icons.py` computes
  `_ROOT = os.path.dirname(_HERE)` and looks for `icons/` there. Without
  the SVGs, the buttons fall back to Unicode glyphs — the toolbar still
  works, but with the wrong icons.

- **Icons in the wrong colour**: the strokes follow Preferences ▸ **Icon line
  colour** (Automatic follows the Light/Dark theme) and the accent fill
  follows **Accent colour**, both read from `views.theme`; if the host does
  not expose them, the fallbacks are used (dark grey and IngeTrazo orange).
  The SVG files themselves are not edited — `currentColor` and `__ACCENT__`
  are replaced at render time, so a theme change repaints the bar.

- **Shortcuts don't fire**: another extension or the host may own the same
  `Shift+…`. Change the shortcut in `tools/toolbar.py` (search for
  `shortcut="Shift+...`).

- **Floating panel not showing**: the **Site Analysis** panel appears
  only when the checkbox in section 12 is checked; the **Radiation /
  Shadows** panel appears only when a radiation or shadow map is visible
  *and* the checkbox in section 11 is checked. Both panels can be dragged
  with the mouse.

- **Radiation/shadow map not visible**: check the **Result in the view**
  dropdown in section 11 (only one map is shown at a time), and confirm
  the `Solar Radiation` layer is visible.

- **OSM download fails**: Overpass rate-limits heavy use. Wait a minute or
  reduce the radius in section 7.

## License

GPL-3.0-or-later, like IngeTrazo. Context building data © OpenStreetMap
contributors.

