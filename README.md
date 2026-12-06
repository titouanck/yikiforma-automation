# Yikiforma

Projet Python en cours de développement pour automatiser des interactions avec Yikiforma à l’aide de Playwright. Le script d’installation est disponible. La connexion et le traitement des cours sont encore en développement.

## Installation

Le script crée l’environnement virtuel `.venv` si nécessaire, installe les dépendances de `requirements.txt` dans cet environnement et vérifie que Chromium est disponible pour Playwright. Une connexion Internet est nécessaire pour télécharger les dépendances et le navigateur lors de la première installation.

Tu peux relancer `python3 install.py` pour vérifier l’installation. Le script réutilise le venv existant et Playwright réutilise Chromium si la version attendue est déjà en cache.

### Windows

Sous Windows, le script requiert WSL. L’installation native via PowerShell n’est pas prise en charge actuellement.

1. Si Ubuntu est déjà installé dans WSL, ouvre-le depuis le menu **Démarrer** et passe à l’étape 3. Sinon, ouvre **PowerShell** en choisissant **Exécuter en tant qu’administrateur**, puis lance `wsl --install -d Ubuntu`.
2. Redémarre Windows, ouvre **Ubuntu** depuis le menu **Démarrer** et crée le nom d’utilisateur et le mot de passe demandés. [Guide d’installation de WSL de Microsoft](https://learn.microsoft.com/fr-fr/windows/wsl/install)
3. Dans le terminal Ubuntu, entre ces commandes une par une pour installer les prérequis et vérifier Python.

   ```bash
   sudo apt update
   sudo apt install python3 python3-venv git
   python3 --version
   ```

4. Toujours dans le terminal Ubuntu, entre ces commandes une par une pour récupérer le projet et l’installer.

   ```bash
   git clone https://github.com/titouanck/yikiforma-automation.git
   cd yikiforma-automation
   python3 install.py
   ```

### macOS ou Linux

Ouvre l’application **Terminal** sur macOS ou Linux, puis saisis cette commande et appuie sur Entrée.

```bash
python3 --version
```

Si le terminal affiche une version comme `Python 3.13.0`, la commande est disponible. Si tu vois `command not found` ou `commande introuvable`, installe Python 3. Sur macOS, utilise l’installateur de [python.org](https://www.python.org/downloads/macos/). Sur Linux, utilise le gestionnaire de paquets de ta distribution. Ouvre ensuite un nouveau terminal et relance `python3 --version`.

L’installation a été testée sur macOS avec Python 3.13.0.

Si tu as Git, copie ces commandes dans le terminal, une ligne à la fois. `cd` te place dans le dossier du projet.

```bash
git clone https://github.com/titouanck/yikiforma-automation.git
cd yikiforma-automation
python3 install.py
```

Tu peux aussi télécharger le projet sans Git. Sur la page GitHub du dépôt, clique sur **Code**, puis **Download ZIP**. Décompresse l’archive. Dans le terminal, tape `cd` suivi d’un espace, glisse le dossier décompressé dans le terminal pour insérer son chemin, puis appuie sur Entrée. Lance ensuite `python3 install.py`.
