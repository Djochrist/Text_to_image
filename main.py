"""
"""Générateur de texte en image

Un utilitaire simple pour convertir du texte en images avec des styles personnalisables.
"""

from pathlib import Path
from typing import Tuple
from PIL import Image, ImageDraw


def create_text_image(
    text: str,
    output_path: str = "text_image.png",
    size: Tuple[int, int] = (300, 100),
    bg_color: str = "white",
    text_color: str = "black",
) -> Path:
    """
    Créer une image avec du texte centré.

    Args:
        text: Le texte à écrire sur l'image
        output_path: Chemin où l'image sera sauvegardée
        size: Dimensions de l'image sous forme (largeur, hauteur)
        bg_color: Nom de la couleur de fond
        text_color: Nom de la couleur du texte

    Returns:
        Chemin vers l'image sauvegardée
    """
    # Créer une nouvelle image
    img = Image.new("RGB", size, color=bg_color)

    # Créer un contexte de dessin
    draw = ImageDraw.Draw(img)

    # Dessiner du texte centré
    draw.text(
        (img.width / 2, img.height / 2),
        text,
        fill=text_color,
        anchor="mm",
    )

    # Sauvegarder l'image
    output_file = Path(output_path)
    img.save(output_file)

    return output_file


if __name__ == "__main__":
    # Exemple d'utilisation
    output = create_text_image("Salut ! Abonnez-vous")
    print(f"Image sauvegardée à : {output}")