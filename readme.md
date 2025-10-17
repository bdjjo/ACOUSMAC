

# AcousMac

AcousMac est un projet qui calcule des coefficients d'absorption acoustique en fonction de divers paramètres physiques.

## Prérequis

Avant de construire le fichier `setup.exe`, assurez-vous d'avoir installé les dépendances requises. Vous pouvez le faire en utilisant le fichier `requirements.txt`. Exécutez la commande suivante dans votre terminal :

```bash
pip install -r requirements.txt
```

## Construction de l'installateur

Pour créer le fichier `setup.exe`, suivez ces étapes :

1. **Installez PyInstaller** si ce n'est pas déjà fait :

   ```bash
   pip install pyinstaller
   ```

2. **Naviguez vers le répertoire du projet** où se trouve votre fichier principal, généralement `main.py`.

3. **Exécutez PyInstaller** avec la commande suivante :

   ```bash
   pyinstaller --onefile --windowed main.py
   ```

   - `--onefile` crée un exécutable unique.
   - `--windowed` empêche l'ouverture d'une console lors de l'exécution de l'application (utile pour les applications GUI).

4. **Localisez le fichier `setup.exe`** dans le répertoire `dist` qui sera créé dans le répertoire de votre projet.

5. **Distribuez le fichier `setup.exe`** pour installer application.

## Utilisation

Après installation, vous pouvez lancez l'application AcousMac pour commencer à utiliser les fonctionnalités.

## Crédits

Ci-joint les auteurs des icônes utilisées dans l'application : <br>
<a href="https://www.flaticon.com/free-icons/refresh" title="refresh icons">Refresh icons created by ultimatearm - Flaticon</a><br>
<a href="https://www.flaticon.com/free-icons/play-button" title="play button icons">Play button icons created by Roundicons - Flaticon</a><br>
<a href="https://www.flaticon.com/free-icons/convert" title="convert icons">Convert icons created by Freepik - Flaticon</a>

## Aide et Support

Pour toute question ou problème, n'hésitez pas à ouvrir une issue dans le dépôt du projet.
