# CODEX REGALIS ULTIME — Bazzite / Calibre

Thème chevaleresque : enluminure sur parchemin, blasons, épées croisées, heaumes, sceaux de cire, couronnes, grimoires, châteaux et ornements d'or ancien.

[Français](README.md) · [English](README.en.md)

[Télécharger la dernière version](https://github.com/schktchp-cmd/codex-regalis-ultimate/releases/latest) · [Consulter la FAQ](docs/FAQ.md)

## Aperçu dans Calibre

![Codex Regalis Ultime dans la bibliothèque Calibre](Apercu-Bibliotheque-Calibre.png)

## Ce que contient cette version

- Un large lot d'icônes PNG avec des noms de ressources Calibre : barre d'outils, menus contextuels, préférences et leurs sous-catégories, lecteur, éditeur, navigation, boîtes de dialogue et actions courantes.
- Variantes Calibre `-for-light-theme.png` et `-for-dark-theme.png`, en plus de la version de base, afin de répondre aux conventions de Calibre 6+; un second set complet **Ordre d'Acier** est inclus comme alternative sélectionnable.
- Un remplacement de `default_cover.png` : couverture héraldique royale pour les livres sans couverture récupérable. Deux couvertures alternatives sont fournies dans `covers/`.
- Un lot d'icônes de formats (`resources/images/mimetypes/`) et d'appareils (`resources/images/devices/`). Les fichiers qui ne correspondent pas au nom d'une ressource dans ta version sont simplement ignorés par Calibre.
- Une palette Calibre `.calibre-palette`, le logo validé en plusieurs tailles, un aperçu et un inventaire CSV.
- Scripts Linux pour installer, faire une sauvegarde complète, désinstaller/annuler l'installation et installer EB Garamond sans `apt` ni privilèges administrateur.
- Un plugin Calibre facultatif pour alterner entre un curseur livre et un curseur flèche, sans modifier le curseur global du bureau.

## Compatibilité

- **Calibre :** le pack vise Calibre 6 et versions ultérieures, avec des variantes d'icônes pour les thèmes clairs et sombres. Les ressources disponibles peuvent varier selon la version ; toutes les versions n'ont pas été testées individuellement.
- **Systèmes :** scripts d'installation pour Linux natif et Flatpak. Bazzite est la cible privilégiée ; aucun installateur Windows ou macOS n'est fourni.
- **Polices :** EB Garamond est facultative et s'installe séparément pour le compte utilisateur.

Les retours indiquant la version de Calibre, le mode d'installation et la distribution Linux sont les bienvenus pour préciser la compatibilité.

## Curseurs personnalisés (plugin facultatif)

Le plugin applique le curseur livre au démarrage dans la fenêtre principale de Calibre. Les deux images fournies sont détourées, transparentes et réduites à la taille standard **32 × 32 px**. Les contrôles qui définissent leur propre curseur, comme les champs de texte, conservent leur curseur natif. Le plugin ne remplace pas le thème de curseur KDE et ne modifie pas les autres applications.

1. Dans Calibre, ouvre **Préférences → Plugins → Charger un plugin depuis un fichier**.
2. Sélectionne `cursor-plugin/Codex-Regalis-Cursor.zip`, puis confirme l'avertissement de sécurité de Calibre.
3. Redémarre Calibre.

Pour alterner, ouvre **Affichage → Codex Regalis — Curseur suivant / Next cursor** (ou ajoute l'action **Curseur Codex Regalis** à une barre d'outils) pour passer du **livre** à la **flèche**, au **curseur normal**, puis de nouveau au livre.

Cette fonction est un plugin séparé du script d'installation des icônes. Elle est conçue pour Linux et n'a pas encore été testée sur toutes les versions de Calibre ni sur Wayland et X11.

## Mode cinéma (grille de couvertures)

Dans Calibre, ouvre **Affichage → Codex Regalis — Mode cinéma / Cinema mode**. La grille de couvertures prend la place centrale ; le navigateur d'étiquettes, les détails du livre et les panneaux secondaires sont temporairement masqués pour laisser plus d'espace aux couvertures. La barre de recherche reste accessible. Réactive la même commande pour retrouver exactement la disposition précédente.

Tu peux aussi choisir le mode cinéma dans le menu déroulant de l'action **Curseur Codex Regalis** ajoutée aux barres d'outils. Pour adapter l'apparence des couvertures, règle leur taille dans **Préférences → Apparence et présentation → Grille de couvertures**.

## Installation (Bazzite avec Flatpak)

### Installation rapide depuis le terminal

Ferme Calibre, puis copie-colle ce bloc complet dans un terminal. Il télécharge le dépôt dans `~/codex-regalis-ultimate`, le met à jour s'il existe déjà, puis lance l'installation automatique. Aucun mot de passe administrateur ni `sudo` n'est nécessaire.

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

Le mode `auto` choisit Flatpak s'il est installé, sinon Calibre natif. Pour choisir explicitement, remplace `auto` par `flatpak` ou `native` à la dernière ligne. La commande installe aussi le plugin de curseur et le mode cinéma dans Calibre. Ferme puis relance Calibre après l'installation.

### Installation manuelle (archive déjà téléchargée)

Les étapes détaillées ci-dessous restent disponibles si tu préfères télécharger l'archive ZIP depuis GitHub ou configurer toi-même le chemin de Calibre.

Depuis le dossier extrait :

```bash
chmod +x install.sh uninstall.sh install-police-eb-garamond.sh audit-installation.sh select-style.sh
./install.sh flatpak
flatpak kill com.calibre_ebook.calibre 2>/dev/null || true
```

Puis ouvre **Calibre — Codex Regalis Ultime** depuis le menu des applications. Le script installe d'abord dans `~/.var/app/com.calibre_ebook.calibre/config/calibre/resources/images` et crée une sauvegarde séparée pour chaque exécution.

Si ton dossier de configuration réel est différent :

```bash
CALIBRE_CONFIG_DIRECTORY='/chemin/affiché-par-Calibre' ./install.sh flatpak
```

### Choisir l'une des deux identités visuelles

Après l'installation, tu peux basculer entre les deux sets complets sans créer une nouvelle sauvegarde :

```bash
./select-style.sh parchemin  # choix principal, enluminure sur parchemin
./select-style.sh acier      # alternative Ordre d'Acier, acier sombre et argent
```

Ferme puis relance Calibre après le changement. Le logo de l'application reste le même dans les deux styles.

## Palette et police

1. Dans Calibre, ouvre **Préférences → Apparence et présentation → Ajuster les couleurs → Importer**, puis sélectionne `Codex-Regalis.calibre-palette`.
2. Pour EB Garamond, lance `./install-police-eb-garamond.sh`, ferme complètement Calibre et relance-le. Sélectionne ensuite EB Garamond dans les préférences de police.

Bazzite n'est pas une distribution Debian : ne lance pas `apt`. Le script de police l'installe uniquement pour ton compte.

## Contrôle et retour arrière

```bash
./audit-installation.sh
./uninstall.sh
```

Le script d'installation conserve les icônes remplacées dans `~/.local/share/codex-regalis-ultimate/`. `uninstall.sh` restaure les fichiers présents avant cette version et retire ceux nouvellement créés. Le plugin se désactive ou se désinstalle dans **Préférences → Plugins**. Redémarre Calibre après l'opération.

Besoin d'aide ? Consulte la [FAQ de dépannage](docs/FAQ.md).

## Couverture et limites techniques (important)

Calibre documente le remplacement d'une icône en plaçant un PNG au **même chemin et au même nom** sous `resources/images` dans son dossier de configuration. Les icônes des menus et de nombreux sous-panneaux de préférences réutilisent ces ressources, donc les fichiers principaux changent également leur représentation dans ces menus.

Le pack couvre une large sélection de noms de ressources connues et ajoute des icônes de formats courants. Il ne peut pas garantir littéralement chaque icône de chaque version de Calibre, tous les modules tiers, icônes construites dynamiquement à l'exécution, icônes du bureau système ou fichiers de thèmes fournis par des plugins. Ces éléments peuvent utiliser un nom différent ou une ressource externe. Le manifeste `INVENTAIRE-ICONES.csv` indique les fichiers inclus.

`default_cover.png` est l'image de secours utilisée par Calibre quand une couverture de livre manque. C'est distinct de la fonctionnalité qui génère des couvertures à partir des métadonnées : pour celle-ci, utilise l'action **Générer la couverture** ou un modèle de couverture personnalisé. Les alternatives dans `covers/` sont des images à choisir manuellement, elles ne sont pas automatiquement affectées aux livres existants.

## Identité visuelle

- Bleu armoiries : `#162338`
- Bordeaux : `#6F1A2A`
- Or ancien : `#CDA34E`
- Parchemin : `#E7D3A2`
- Acier : `#B1BECA`
- Titres / interface : Cinzel ou EB Garamond ; la police doit être installée séparément.

## Note sur la création

Une petite partie de ce projet a été réalisée en « vibe coding », avec l'aide d'outils d'IA pour explorer des idées et travailler sur certains changements. Le projet, ses choix de conception et sa validation restent sous la responsabilité de son auteur.
