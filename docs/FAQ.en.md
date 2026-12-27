# Troubleshooting FAQ

[Français](FAQ.md) · [English](FAQ.en.md)

## The icons have not changed

Fully close Calibre after installation, then relaunch it using **Calibre — Codex Regalis Ultime**. For Flatpak, close the app with:

```bash
flatpak kill com.calibre_ebook.calibre
```

Also check that you selected the right installation mode (`flatpak` or `native`). If Calibre uses a custom configuration directory, reinstall with `CALIBRE_CONFIG_DIRECTORY` set to the directory shown in Calibre.

## The script cannot find Calibre or its configuration directory

For Flatpak, check that Calibre is installed with the app ID `com.calibre_ebook.calibre`. For a native installation or a custom configuration path, specify the configuration directory explicitly:

```bash
CALIBRE_CONFIG_DIRECTORY='/path/to/calibre/configuration' ./install.sh native
```

For Flatpak, replace `native` with `flatpak`. Use Calibre's configuration directory itself, not its `resources/images` subdirectory.

## How do I switch styles?

After installation, run `./select-style.sh parchemin` or `./select-style.sh acier`, then restart Calibre. Switching styles does not create a new backup; `./uninstall.sh` restores the files backed up during the original installation.

## The palette or font has not changed

Icons, the color palette, and fonts are separate. Import `Codex-Regalis.calibre-palette` from **Preferences → Look & feel → Adjust colors → Import**. To install EB Garamond, run `./install-police-eb-garamond.sh`, restart Calibre, and select the font in its preferences.

## How do I undo the installation?

From the extracted project folder, run:

```bash
./uninstall.sh
```

The script restores backed-up images and removes resources newly installed by the pack. Backups are kept under `~/.local/share/codex-regalis-ultimate/`. Restart Calibre afterward.

## Which Calibre versions are supported?

The pack targets Calibre 6 and later, but not every version or Linux distribution has been tested individually. When reporting an issue, include your Calibre version, Linux distribution, and whether you use Flatpak or a native installation.

## How do I switch between the custom cursors?

Install `cursor-plugin/Codex-Regalis-Cursor.zip` from **Preferences → Plugins → Load plugin from file**, then restart Calibre. The cursor applies only to Calibre's main window; widgets that choose their own cursor, such as text fields, keep theirs. Add **Codex Regalis Cursor** to a toolbar and click it to cycle between the book, arrow, and system cursor. The transparent cursor images use the standard 32 × 32 px size.

The quick installer installs the plugin automatically. You can also add it manually from **Preferences → Plugins → Load plugin from file**. Disable or uninstall it in Calibre's plugin preferences; `uninstall.sh` restores the icons but does not remove Calibre plugins.

## How do I enable Cinema mode?

After installation and restart, open **View → Codex Regalis — Mode cinéma / Cinema mode**. The cover grid expands and the side panels are temporarily hidden. Select the command again to restore your previous layout. The mode is also available from the plugin toolbar button's drop-down menu.
