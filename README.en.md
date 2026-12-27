# CODEX REGALIS ULTIME — Bazzite / Calibre

A chivalric theme inspired by illuminated manuscripts, heraldry, crossed swords, helmets, wax seals, crowns, grimoires, castles, and antique gold.

[Français](README.md) · [English](README.en.md)

[Download the latest release](https://github.com/schktchp-cmd/codex-regalis-ultimate/releases/latest) · [Read the troubleshooting FAQ](docs/FAQ.en.md)

## Calibre preview

![Codex Regalis Ultime in the Calibre library](Apercu-Bibliotheque-Calibre.png)

## What's included

- A large set of PNG icons using Calibre resource names, covering the toolbar, context menus, preferences and their subcategories, ebook viewer, editor, navigation, dialogs, and common actions.
- Light- and dark-theme icon variants (`-for-light-theme.png` and `-for-dark-theme.png`) following Calibre 6+ conventions, plus a complete **Order of Steel** alternative style.
- A heraldic `default_cover.png` for books without a retrievable cover. Two alternative covers are included in `covers/`.
- Themed format icons (`resources/images/mimetypes/`) and device icons (`resources/images/devices/`). Calibre simply ignores resource names it does not use.
- A Calibre `.calibre-palette`, application logos in several sizes, previews, and a CSV icon inventory.
- Linux scripts to install, back up, uninstall/roll back, and install EB Garamond without `apt` or administrator privileges.
- An optional Calibre plugin that switches between book and arrow cursors without changing the desktop-wide cursor.

## Compatibility

- **Calibre:** Targets Calibre 6 and later, with icon variants for light and dark themes. Available resources vary by version; not every release has been tested individually.
- **Systems:** Installation scripts support native Linux and Flatpak. Bazzite is the primary target; no Windows or macOS installer is provided.
- **Fonts:** EB Garamond is optional and installed separately for your user account.

Feedback is welcome. Please include your Calibre version, Linux distribution, and whether you use Flatpak or a native installation.

## Custom cursors (optional plugin)

The plugin applies the book cursor at startup in Calibre's main window. Both supplied images have transparent backgrounds and are resized to the standard **32 × 32 px** cursor size. Widgets that set their own cursor, such as text fields, keep their usual cursor. The plugin does not replace the KDE cursor theme or affect other applications.

1. In Calibre, open **Preferences → Plugins → Load plugin from file**.
2. Select `cursor-plugin/Codex-Regalis-Cursor.zip` and confirm Calibre's security warning.
3. Restart Calibre.

To switch cursors, open **View → Codex Regalis — Curseur suivant / Next cursor** (or add **Codex Regalis Cursor** to a toolbar). Each click cycles from the **book** to the **arrow**, to the **system cursor**, and back to the book.

This plugin is separate from the icon installation script. It is intended for Linux and has not yet been tested on every Calibre version or under both Wayland and X11.

## Cinema mode (cover grid)

In Calibre, open **View → Codex Regalis — Mode cinéma / Cinema mode**. The cover grid fills the central area; the tag browser, book details, and secondary panels are temporarily hidden to give the covers more room. The search bar remains available. Select the same command again to restore your exact previous layout.

You can also choose Cinema mode from the **Codex Regalis Cursor** toolbar button's drop-down menu. To adjust cover appearance, change the cover size under **Preferences → Look & feel → Cover grid**.

## Install on Bazzite (Flatpak)

### Quick install from the terminal

Close Calibre, then copy and paste this entire block into a terminal. It downloads the repository to `~/codex-regalis-ultimate`, updates it if it is already there, and runs the installer automatically. No administrator password or `sudo` is needed.

```bash
DEST="$HOME/codex-regalis-ultimate"
if [ -d "$DEST/.git" ]; then
  git -C "$DEST" pull --ff-only || exit 1
else
  git clone --depth 1 https://github.com/schktchp-cmd/codex-regalis-ultimate.git "$DEST" || exit 1
fi
cd "$DEST" || exit 1
chmod +x install.sh uninstall.sh install-police-eb-garamond.sh audit-installation.sh select-style.sh
./install.sh auto
```

`auto` selects Flatpak if it is installed, otherwise native Calibre. To choose explicitly, replace `auto` on the last line with `flatpak` or `native`. The command also installs the cursor plugin and Cinema mode into Calibre. Close and restart Calibre after installation.

### Manual installation (archive already downloaded)

The detailed steps below are still available if you prefer to download the ZIP archive from GitHub or configure Calibre's path yourself.

From the extracted project folder:

```bash
chmod +x install.sh uninstall.sh install-police-eb-garamond.sh audit-installation.sh select-style.sh
./install.sh flatpak
flatpak kill com.calibre_ebook.calibre 2>/dev/null || true
```

Then launch **Calibre — Codex Regalis Ultime** from your applications menu. The script installs the icons to `~/.var/app/com.calibre_ebook.calibre/config/calibre/resources/images` by default and creates a separate backup for each installation run.

If Calibre uses a different configuration directory:

```bash
CALIBRE_CONFIG_DIRECTORY='/path/shown-by-Calibre' ./install.sh flatpak
```

### Choose a visual style

After installation, switch between the two complete icon sets without creating a new backup:

```bash
./select-style.sh parchemin  # parchment style
./select-style.sh acier      # dark steel and silver, Order of Steel
```

Close and restart Calibre after switching styles. The application logo remains the same for both styles.

## Palette and font

1. In Calibre, open **Preferences → Look & feel → Adjust colors → Import**, then select `Codex-Regalis.calibre-palette`.
2. To install EB Garamond, run `./install-police-eb-garamond.sh`, fully close and restart Calibre, then select EB Garamond in the font preferences.

Bazzite is not a Debian-based distribution; do not use `apt`. The font installer installs the font for your user account only.

## Audit and rollback

```bash
./audit-installation.sh
./uninstall.sh
```

The installer keeps backups of replaced icons under `~/.local/share/codex-regalis-ultimate/`. `uninstall.sh` restores files that existed before installation and removes files that were newly added. Disable or uninstall the plugin in **Preferences → Plugins**. Restart Calibre afterward.

Need help? See the [troubleshooting FAQ](docs/FAQ.en.md).

## Coverage and technical limitations

Calibre supports replacing an icon by placing a PNG with the **same path and filename** under `resources/images` in its configuration directory. Menus and many preference subpanels reuse these resources, so replacing a main icon may also change its appearance in those menus.

The pack covers a broad selection of known resource names and adds icons for common formats. It cannot guarantee every icon in every Calibre version, third-party plugins, icons created dynamically at runtime, system desktop icons, or plugin-provided theme files. Those may use a different name or an external resource. See `INVENTAIRE-ICONES.csv` for the included files.

`default_cover.png` is the fallback image Calibre uses when a book has no cover. It is separate from generating a cover from metadata: use Calibre's **Generate cover** action or a custom cover template for that. The alternatives in `covers/` must be selected manually and are not automatically assigned to existing books.

## Visual identity

- Heraldic blue: `#162338`
- Burgundy: `#6F1A2A`
- Antique gold: `#CDA34E`
- Parchment: `#E7D3A2`
- Steel: `#B1BECA`
- Headings/interface: Cinzel or EB Garamond; fonts must be installed separately.

## Development note

A small part of this project was created through “vibe coding,” with AI tools helping explore ideas and work on some changes. The project, its design choices, and its validation remain the responsibility of its author.
