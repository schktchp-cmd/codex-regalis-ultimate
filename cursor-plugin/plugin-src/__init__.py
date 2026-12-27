from calibre.customize import InterfaceActionBase


class CodexRegalisCursorPlugin(InterfaceActionBase):
    name = "Codex Regalis Cursor"
    description = "Adds a heraldic feather cursor to Calibre's main window"
    supported_platforms = ["linux"]
    author = "schktchp-cmd"
    version = (1, 0, 0)
    minimum_calibre_version = (6, 0, 0)
    actual_plugin = "calibre_plugins.codex_regalis_cursor.ui:CursorAction"
