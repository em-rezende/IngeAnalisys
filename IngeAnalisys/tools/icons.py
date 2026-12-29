# SPDX-License-Identifier: GPL-3.0-or-later
# Modified 2026-11 by Ezequiel M. Rezende (@em-rezende): see CREDITS.md.
"""Theme-aware SVG icon engine for Site Analysis.

One SVG per action lives in ``icons/`` next to the package ``__init__.py``.
Instead of a fixed colour the files carry two tokens:

- ``currentColor`` — the lines: painted with IngeTrazo's line colour
  (``views.theme.icon_ink()``, Preferences ▸ **Icon line colour**, whose
  Automatic follows the Light/Dark theme);
- ``__ACCENT__`` — the filled shapes: painted with ``views.theme.accent_color()``
  (Preferences ▸ General ▸ **Accent colour**).

``QSvgRenderer`` (Qt SVG Tiny) does not understand ``currentColor``, so the
tokens are replaced in the SVG *text* before the renderer is built; renderers
are cached by ``(file, ink, accent)``, so a theme or accent change is just
another renderer — there is no ``*_light.svg`` duplicate to pick any more.

The icon reaches Qt as a :class:`QIconEngine`: ``paint()`` draws the vector
(so it follows the device pixel ratio of the painter) and ``scaledPixmap()``
returns a pixmap that already carries the ``devicePixelRatio`` — crisp at
125 / 150 / 200 %. The size is IngeTrazo's
(``views.icons.toolbar_icon_px()``: 20/24/32/40 px, see
:func:`toolbar_icon_size`).

Every ``views.*`` import happens inside a function and is guarded: the package
is imported before the host has an interface, and an older host may not have
those modules. On failure the palette and the IngeTrazo orange are used.
"""
from __future__ import annotations

import os

from PySide6.QtCore import QByteArray, QRect, QSize, Qt
from PySide6.QtGui import (
    QColor,
    QIcon,
    QIconEngine,
    QPainter,
    QPalette,
    QPixmap,
)
from PySide6.QtSvg import QSvgRenderer

#: ``icons.py`` lives inside ``tools/``; the SVGs live in
#: ``<package>/icons/`` (one level up).
_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(_HERE)
_ICONS_DIR = os.path.join(_ROOT, "icons")

#: SVG text, read once per path.
_svg_cache: dict[str, str] = {}
#: Renderer per (path, ink, accent) — one entry per theme in use.
_renderer_cache: dict[tuple[str, str, str], QSvgRenderer] = {}
#: Above this, old themes are dropped (the accent picker can make many).
_MAX_RENDERERS = 64

#: IngeTrazo's fallbacks, used when the host API is not there.
_FALLBACK_INK = QColor(40, 44, 52)
_FALLBACK_ACCENT = QColor(232, 116, 42)
_FALLBACK_ICON_PX = 24


# --------------------------------------------------------------------------- theme colours

def _theme_ink() -> QColor:
    """Cor das linhas: respeita 'Icon line colour' e o tema Light/Dark."""
    try:
        from views.theme import icon_ink
        c = icon_ink()
        if isinstance(c, QColor) and c.isValid():
            return c
    except Exception:                                  # noqa: BLE001
        pass
    try:
        from PySide6.QtWidgets import QApplication
        app = QApplication.instance()
        if app is not None:
            return app.palette().color(QPalette.ColorRole.WindowText)
    except Exception:                                  # noqa: BLE001
        pass
    return QColor(_FALLBACK_INK)


def _theme_accent() -> QColor:
    """Cor de destaque: respeita 'Accent colour'."""
    try:
        from views.theme import accent_color
        c = accent_color()
        if isinstance(c, QColor) and c.isValid():
            return c
    except Exception:                                  # noqa: BLE001
        pass
    return QColor(_FALLBACK_ACCENT)


# --------------------------------------------------------------------------- SVG theme engine

def _read_svg(path: str) -> str:
    """Texto do SVG, lido uma vez (os ícones não mudam em execução)."""
    if path in _svg_cache:
        return _svg_cache[path]
    try:
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
    except Exception:                                  # noqa: BLE001
        text = ""
    _svg_cache[path] = text
    return text


def _renderer_for(path: str) -> QSvgRenderer:
    """``QSvgRenderer`` do arquivo com ink/accent atuais (cacheado)."""
    text = _read_svg(path)
    if not text:
        return QSvgRenderer()
    ink = _theme_ink().name()
    accent = _theme_accent().name()
    cache_key = (path, ink, accent)
    cached = _renderer_cache.get(cache_key)
    if cached is not None:
        return cached
    data = (
        text
        .replace("currentColor", ink)
        .replace("__ACCENT__", accent)
        .replace("var(--accent)", accent)
        .replace("var(--icon-accent)", accent)
    ).encode("utf-8")
    renderer = QSvgRenderer(QByteArray(data))
    if renderer.isValid():
        if len(_renderer_cache) >= _MAX_RENDERERS:
            _renderer_cache.clear()
        _renderer_cache[cache_key] = renderer
    return renderer


class _SvgThemeEngine(QIconEngine):
    """Desenha o SVG em qualquer tamanho com ink/accent atuais.

    A espessura do traço fica no viewBox do SVG e escala proporcionalmente ao
    tamanho pedido — mesma convenção dos ícones nativos do IngeTrazo. O
    ``paint()`` é vetorial (acompanha o devicePixelRatio do painter) e
    ``scaledPixmap()`` devolve o pixmap já na escala pedida, para os menus e
    estilos que desenham pixmaps em vez de pintar o ícone.
    """

    def __init__(self, svg_path: str) -> None:
        super().__init__()
        self._path = svg_path

    def clone(self):
        return _SvgThemeEngine(self._path)

    def key(self):
        return (
            f"IngeAnalisys:{self._path}:"
            f"{_theme_ink().name()}:{_theme_accent().name()}"
        )

    def paint(self, painter, rect, mode, state):
        r = _renderer_for(self._path)
        if not r.isValid():
            return
        painter.save()
        if mode == QIcon.Disabled:
            painter.setOpacity(painter.opacity() * 0.35)
        painter.setRenderHint(QPainter.Antialiasing, True)
        r.render(painter, rect)
        painter.restore()

    def pixmap(self, size, mode, state):
        return self.scaledPixmap(size, mode, state, 1.0)

    def scaledPixmap(self, size, mode, state, scale):
        """Pixmap em ``scale`` px físicos por px lógico (nítido em HiDPI).

        O pixmap sai com o ``devicePixelRatio`` pedido, por isso o
        :class:`QPainter` desenha em pixels lógicos e o Qt o mostra no tamanho
        certo — igual ao ``mark_pixmap()`` do host.
        """
        dpr = max(1.0, float(scale or 1.0))
        width = max(1, int(round(size.width() * dpr)))
        height = max(1, int(round(size.height() * dpr)))
        pm = QPixmap(width, height)
        pm.setDevicePixelRatio(dpr)
        pm.fill(Qt.GlobalColor.transparent)
        p = QPainter(pm)
        self.paint(p, QRect(0, 0, size.width(), size.height()), mode, state)
        p.end()
        return pm


def load_icon(base_name: str, window=None) -> QIcon:
    """Carrega um SVG que segue ink, Icon line colour e Accent do tema.

    Só existe o ícone padrão (``<base_name>.svg``) — não há mais variantes
    ``_light.svg``. Devolve um ``QIcon`` nulo quando o SVG não existe, e quem
    chama cai num glifo Unicode. ``window`` é aceito para manter a assinatura
    dos chamadores antigos (a cor vem de ``views.theme``, não da janela).
    """
    if not base_name or not os.path.isdir(_ICONS_DIR):
        return QIcon()
    if base_name.endswith(".svg"):
        base_name = base_name[:-4]

    path = os.path.join(_ICONS_DIR, base_name + ".svg")
    if os.path.isfile(path):
        return QIcon(_SvgThemeEngine(path))
    return QIcon()


# --------------------------------------------------------------------------- icon size

def toolbar_icon_size() -> QSize:
    """Tamanho oficial dos ícones de toolbar do IngeTrazo (px).

    Lê a preferência via ``views.icons.toolbar_icon_px()``, que devolve o valor
    de Preferences ▸ General ▸ Toolbar icons — ``TOOLBAR_ICON_SIZES`` do host:
    Small 20 px (padrão), Normal 24 px, Large 32 px, Extra large 40 px. Cai
    para 24 px se o host não expuser a API.
    """
    try:
        from views.icons import toolbar_icon_px
        px = int(toolbar_icon_px())
        if px > 0:
            return QSize(px, px)
    except Exception:                                  # noqa: BLE001
        pass
    return QSize(_FALLBACK_ICON_PX, _FALLBACK_ICON_PX)


def apply_icon_size(toolbar) -> None:
    """Aplica o tamanho oficial na QToolBar (idempotente)."""
    if toolbar is None:
        return
    try:
        size = toolbar_icon_size()
        if size.isValid():
            toolbar.setIconSize(size)
    except Exception:                                  # noqa: BLE001
        pass


__all__ = [
    "apply_icon_size",
    "load_icon",
    "toolbar_icon_size",
]
