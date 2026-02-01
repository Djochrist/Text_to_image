# Générateur de texte en image

Un utilitaire simple pour convertir du texte en images avec des styles personnalisables.

## Fonctionnalités

-  Créer des images à partir de texte
- Personnaliser les couleurs (fond et texte)
- Ajuster les dimensions de l'image
- Sauvegarder en PNG

## Installation

1. Installer `uv` :
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

2. Installer les dépendances :
```bash
uv sync
```

## Utilisation

```python
from main import create_text_image

# Utilisation basique
output = create_text_image("Salut ! Abonnez-vous")

# Utilisation avancée
output = create_text_image(
    text="Mon texte",
    output_path="mon_image.png",
    size=(400, 150),
    bg_color="blue",
    text_color="white"
)
```

Ou directement via le terminal :
```bash
uv run main.py
```

## Configuration requise

- Python 3.8+
- Dépendances listées dans `pyproject.toml`

