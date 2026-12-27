from copy import deepcopy

from qt.core import QAction, QCursor, QPixmap, QToolButton

from calibre.gui2.actions import InterfaceAction


CURSORS = (
    ("assets/book-cursor.png", (4, 2)),
    ("assets/arrow-cursor.png", (5, 2)),
)
DEFAULT_CURSOR = 2
HIDDEN_IN_CINEMA_MODE = ("tag_browser", "book_details", "cover_browser", "quick_view")


class CursorAction(InterfaceAction):
    name = "Codex Regalis Cursor"
    action_spec = ("Curseur Codex Regalis", None, "Alterner entre le livre, la flèche et le curseur normal", None)
    action_add_menu = True
    popup_type = QToolButton.ToolButtonPopupMode.InstantPopup

    def genesis(self):
        self.previous_cursor = self.gui.cursor()
        self.cursors = []
        for resource, hotspot in CURSORS:
            data = get_resources(resource)
            if not data:
                raise RuntimeError(f"Cursor image not found in plugin: {resource}")
            pixmap = QPixmap()
            if not pixmap.loadFromData(data, "PNG"):
                raise RuntimeError(f"Could not load cursor image from plugin: {resource}")
            self.cursors.append(QCursor(pixmap, *hotspot))

        self.cursor_mode = 0
        self.gui.setCursor(self.cursors[self.cursor_mode])
        self.cinema_mode = False
        self.saved_layout = None
        self.layout_action = self.gui.iactions.get("Layout Actions")
        if self.layout_action is None:
            raise RuntimeError("Calibre's Layout Actions plugin is unavailable")

        menu = self.qaction.menu()
        if menu is None:
            raise RuntimeError("Calibre did not create the cursor plugin menu")
        self.cinema_menu_action = menu.addAction("Mode cinéma / Cinema mode")
        self.cinema_menu_action.setCheckable(True)
        self.cinema_menu_action.triggered.connect(self.toggle_cinema_mode)
        self.cursor_menu_action = menu.addAction("Curseur suivant / Next cursor")
        self.cursor_menu_action.triggered.connect(self.cycle_cursor)
        self.update_cursor_action_text()

    def initialization_complete(self):
        view_plugin = self.gui.iactions.get("View")
        view_menu = getattr(view_plugin, "view_menu", None)
        if view_menu is None:
            return

        self.view_menu_separator = view_menu.addSeparator()
        self.view_cinema_action = QAction("Codex Regalis — Mode cinéma / Cinema mode", self.gui)
        self.view_cinema_action.setCheckable(True)
        self.view_cinema_action.triggered.connect(self.toggle_cinema_mode)
        view_menu.addAction(self.view_cinema_action)
        self.view_cursor_action = QAction("Codex Regalis — Curseur suivant / Next cursor", self.gui)
        self.view_cursor_action.triggered.connect(self.cycle_cursor)
        view_menu.addAction(self.view_cursor_action)

    def cycle_cursor(self, checked=False):
        self.cursor_mode = (self.cursor_mode + 1) % (DEFAULT_CURSOR + 1)
        if self.cursor_mode == DEFAULT_CURSOR:
            self.gui.setCursor(self.previous_cursor)
        else:
            self.gui.setCursor(self.cursors[self.cursor_mode])
        self.update_cursor_action_text()

    def update_cursor_action_text(self):
        next_cursor = ("la flèche / arrow", "le curseur normal / system cursor", "le livre / book")[self.cursor_mode]
        text = f"Curseur Codex Regalis : passer à {next_cursor}"
        if hasattr(self, "cursor_menu_action"):
            self.cursor_menu_action.setText(text)
        if hasattr(self, "view_cursor_action"):
            self.view_cursor_action.setText(text)

    def toggle_cinema_mode(self, checked=False):
        if self.cinema_mode:
            self.layout_action.apply_settings(self.saved_layout)
            self.saved_layout = None
            self.cinema_mode = False
        else:
            self.saved_layout = self.layout_action.current_settings()
            cinema_layout = deepcopy(self.saved_layout)
            for key in ("wide_visibility", "narrow_visibility"):
                visibility = cinema_layout[key]
                for panel in HIDDEN_IN_CINEMA_MODE:
                    visibility[panel] = False
            cinema_layout["alternate_view"] = "grid"
            self.layout_action.apply_settings(cinema_layout)
            self.cinema_mode = True

        self.cinema_menu_action.setChecked(self.cinema_mode)
        if hasattr(self, "view_cinema_action"):
            self.view_cinema_action.setChecked(self.cinema_mode)

    def shutting_down(self):
        if self.cinema_mode:
            self.layout_action.apply_settings(self.saved_layout)
            self.saved_layout = None
            self.cinema_mode = False
        if self.cursor_mode != DEFAULT_CURSOR:
            self.gui.setCursor(self.previous_cursor)
        if hasattr(self, "view_cinema_action"):
            view_plugin = self.gui.iactions.get("View")
            view_menu = getattr(view_plugin, "view_menu", None)
            if view_menu is not None:
                view_menu.removeAction(self.view_menu_separator)
                view_menu.removeAction(self.view_cinema_action)
                view_menu.removeAction(self.view_cursor_action)
