# Esclerometro
# Creado por: Ingeniero Jose Luis Puente

#todo1: agregar opciones de inclinacion de esclerometro
import numpy as np

def resistencia(puntos):
    if len(puntos) < 10:
        return "Error: Se requieren al menos 10 puntos para calcular la resistencia."

    sorted_puntos = sorted(puntos)
    puntos_filtrados = sorted_puntos[1:-1]  # Eliminar el valor más bajo y el más alto

    media = sum(puntos_filtrados) / len(puntos_filtrados)