from qt.core import QCursor, QPixmap

from calibre.gui2.actions import InterfaceAction


CURSORS = (
    ("assets/book-cursor.png", (4, 2)),
    ("assets/arrow-cursor.png", (5, 2)),
)
DEFAULT_CURSOR = 2


class CursorAction(InterfaceAction):
    name = "Codex Regalis Cursor"
    action_spec = ("Curseur Codex Regalis", None, "Alterner entre le livre, la flèche et le curseur normal", None)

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
        self.update_action_text()
        self.qaction.triggered.connect(self.cycle_cursor)

    def cycle_cursor(self, checked=False):
        self.cursor_mode = (self.cursor_mode + 1) % (DEFAULT_CURSOR + 1)
        if self.cursor_mode == DEFAULT_CURSOR:
            self.gui.setCursor(self.previous_cursor)
        else:
            self.gui.setCursor(self.cursors[self.cursor_mode])
        self.update_action_text()

    def update_action_text(self):
        next_cursor = ("la flèche", "le curseur normal", "le livre")[self.cursor_mode]
        self.qaction.setText(f"Curseur Codex Regalis : passer à {next_cursor}")

    def shutting_down(self):
        if self.cursor_mode != DEFAULT_CURSOR:
            self.gui.setCursor(self.previous_cursor)
