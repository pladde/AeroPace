import math


def calculate_bearing(lat1: float, lon1: float, lat2: float, lon2: float) -> int:
    """Berechnet die Himmelsrichtung (Bearing) von Punkt 1 zu Punkt 2 in Grad (0–360).

    Args:
        lat1 (float): Breitengrad des Startpunkts.
        lon1 (float): Längengrad des Startpunkts.
        lat2 (float): Breitengrad des Zielpunkts.
        lon2 (float): Längengrad des Zielpunkts.

    Returns:
        int: Richtung in Grad zwischen 0 und 360 
        0 (N):
        45 (NE):
        90 (E):
        135 (SO):
        180 (S):
        225 (SW):
        270 (W):
        315 (NW):
    """
    dy = lat2 - lat1
    dlon = lon2 - lon1
    dx = dlon * math.cos(math.radians(lat1))

    angle = math.degrees(math.atan2(dx, dy))
    bearing = angle % 360

    return round(bearing)
