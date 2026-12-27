from qt.core import QCursor, QPixmap

from calibre.gui2.actions import InterfaceAction


CURSOR_RESOURCE = "assets/quill-cursor.svg"
HOTSPOT = (3, 16)


class CursorAction(InterfaceAction):
    name = "Codex Regalis Cursor"
    action_spec = ("Curseur Codex Regalis", None, "Activer ou désactiver le curseur plume", None)

    def genesis(self):
        self.cursor_enabled = False
        data = get_resources(CURSOR_RESOURCE)
        if not data:
            raise RuntimeError(f"Cursor image not found in plugin: {CURSOR_RESOURCE}")

        pixmap = QPixmap()
        if not pixmap.loadFromData(data, "SVG"):
            raise RuntimeError(f"Could not load cursor image from plugin: {CURSOR_RESOURCE}")

        self.previous_cursor = self.gui.cursor()
        self.cursor = QCursor(pixmap, *HOTSPOT)
        self.cursor_enabled = True
        self.gui.setCursor(self.cursor)
        self.qaction.triggered.connect(self.toggle_cursor)

    def toggle_cursor(self, checked=False):
        if self.cursor_enabled:
            self.gui.setCursor(self.previous_cursor)
            self.cursor_enabled = False
            self.qaction.setText("Activer le curseur Codex Regalis")
        else:
            self.gui.setCursor(self.cursor)
            self.cursor_enabled = True
            self.qaction.setText("Désactiver le curseur Codex Regalis")

    def shutting_down(self):
        if self.cursor_enabled:
            self.gui.setCursor(self.previous_cursor)
