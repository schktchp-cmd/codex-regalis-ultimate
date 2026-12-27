from calibre.customize import InterfaceActionBase


class CodexRegalisCursorPlugin(InterfaceActionBase):
    name = "Codex Regalis Cursor"
    description = "Adds heraldic cursors and a cover-grid cinema mode to Calibre"
    supported_platforms = ["linux"]
    author = "schktchp-cmd"
    version = (1, 2, 0)
    minimum_calibre_version = (6, 0, 0)
    actual_plugin = "calibre_plugins.codex_regalis_cursor.ui:CursorAction"
