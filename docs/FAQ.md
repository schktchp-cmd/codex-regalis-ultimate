# FAQ et dépannage

[Français](FAQ.md) · [English](FAQ.en.md)

## Les icônes n'ont pas changé

Ferme complètement Calibre après l'installation, puis relance-le avec **Calibre — Codex Regalis Ultime**. En Flatpak, tu peux fermer l'application avec :

```bash
flatpak kill com.calibre_ebook.calibre
```

Vérifie aussi que tu as choisi le bon mode d'installation (`flatpak` ou `native`). Si Calibre utilise un dossier de configuration personnalisé, réinstalle en définissant `CALIBRE_CONFIG_DIRECTORY` sur le dossier affiché dans Calibre.

## Le script ne trouve pas Calibre ou le dossier de configuration

Pour Flatpak, vérifie que Calibre est installé sous l'identifiant `com.calibre_ebook.calibre`. Pour une installation native ou un chemin personnalisé, indique explicitement le dossier de configuration :

```bash
CALIBRE_CONFIG_DIRECTORY='/chemin/vers/la/configuration/calibre' ./install.sh native
```

Pour Flatpak, remplace `native` par `flatpak`. Le chemin doit être le dossier de configuration de Calibre, pas son sous-dossier `resources/images`.

## Comment passer d'un style à l'autre ?

Après l'installation, lance `./select-style.sh parchemin` ou `./select-style.sh acier`, puis redémarre Calibre. Le changement de style ne crée pas de nouvelle sauvegarde ; `./uninstall.sh` restaure les fichiers sauvegardés lors de l'installation initiale.

## La palette ou la police n'a pas changé

Les icônes, la palette et la police sont des éléments séparés. Importe `Codex-Regalis.calibre-palette` dans **Préférences → Apparence et présentation → Ajuster les couleurs → Importer**. Pour EB Garamond, lance `./install-police-eb-garamond.sh`, redémarre Calibre, puis sélectionne la police dans ses préférences.

## Comment revenir en arrière ?

Depuis le dossier extrait, lance :

```bash
./uninstall.sh
```

Le script restaure les images sauvegardées et supprime les nouvelles ressources installées par le pack. Les sauvegardes sont conservées sous `~/.local/share/codex-regalis-ultimate/`. Redémarre ensuite Calibre.

## Quelle version de Calibre est prise en charge ?

Le pack vise Calibre 6 et les versions ultérieures, mais toutes les versions et distributions n'ont pas été testées individuellement. En signalant un problème, indique la version de Calibre, ta distribution et si Calibre est installé en Flatpak ou en natif.

## Comment alterner entre les curseurs personnalisés ?

Installe `cursor-plugin/Codex-Regalis-Cursor.zip` avec **Préférences → Plugins → Charger un plugin depuis un fichier**, puis redémarre Calibre. Le curseur ne s'applique qu'à la fenêtre principale de Calibre ; les contrôles qui choisissent leur propre curseur, comme les champs de texte, conservent le leur. Ajoute l'action **Curseur Codex Regalis** à une barre d'outils et clique dessus pour alterner entre le livre, la flèche et le curseur normal. Les images des curseurs sont transparentes et au format standard 32 × 32 px.

Le script d'installation rapide l'installe automatiquement. Tu peux aussi l'ajouter manuellement avec **Préférences → Plugins → Charger un plugin depuis un fichier**. Désactive-le ou désinstalle-le depuis les préférences des plugins ; `uninstall.sh` restaure les icônes mais ne désinstalle pas les plugins Calibre.

## Comment activer le mode cinéma ?

Après installation et redémarrage, ouvre **Affichage → Codex Regalis — Mode cinéma / Cinema mode**. La grille de couvertures s'affiche avec plus d'espace et les panneaux latéraux sont masqués temporairement. Choisis de nouveau la commande pour restaurer la disposition précédente. L'action est aussi accessible dans le menu déroulant du bouton de barre d'outils du plugin.
