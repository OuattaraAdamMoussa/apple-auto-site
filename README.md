# Projet Selenium + Python

## Installation

1. Créez un environnement virtuel :
   ```bash
   Installer de python et de pip
   Dans mon cas j'utilise Pycharm (comme editeur de code)
   python -m venv venv
   source venv/bin/activate  # Linux/macOS
   # ou
   venv\Scripts\activate     # Windows
   Installer les prérequis mentionnés dans le fichier requirements.txt
   pip install -r requirements.txt
   
**Structure du projet**

apple-auto-site/
│
├── src/
│   ├── main/
│   │   ├── pages/
│   │   │   ├── base_page.py          # Classe de base pour les pages
│   │   │   └── apple_home_page.py    # Page d'accueil Apple
│   │   ├── tests/
│   │   │   └── test_apple_click.py   # Test qui clique sur "En savoir plus"
│   │   └── utils/
│   │       └── driver_factory.py     # Fonction pour créer le navigateur
│
├── requirements.txt                  # Dépendances à installer
├── pytest.ini                        # Configuration de PyTest
├── .gitignore                        # Fichiers à ignorer avec Git
└── README.md                         # Ce fichier