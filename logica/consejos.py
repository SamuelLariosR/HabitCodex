# Consejo al azar para el pie de las paginas (version 0.2).

import random

# Lista fija; el texto exacto esta en DISENO.md.
CONSEJOS = (
    "Empieza con algo pequeño: cinco minutos cuentan.",
    "Haz tu hábito a la misma hora cada día.",
    "Si fallas un día, vuelve mañana sin culparte.",
    "Deja a la vista lo que necesitas para tu hábito.",
    "Celebra cada día cumplido, por pequeño que sea.",
)


def consejo_al_azar(elegir=random.choice):
    """Devuelve uno de los consejos; `elegir` se cambia en las pruebas."""
    return elegir(CONSEJOS)
