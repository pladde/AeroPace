from dataclasses import dataclass
from datetime import datetime


@dataclass
class Segment:
    """Ein vereinfachter Streckenabschnitt eines GPX-Tracks.

    Attributes:
        distance_m (float): Zurückgelegte Strecke des Segments in Metern.
        bearing_deg (int): Bewegungsrichtung (Himmelsrichtung) in Grad (0–360).
        duration_s (float): Benötigte Zeit für das Segment in Sekunden.
        start_time (datetime): Startzeitpunkt des Segments.
        end_time (datetime): Endzeitpunkt des Segments.
    """

    #start_lat: float
    #start_lon: float
    #end_lat: float
    #end_lon: float

    distance_m: float
    bearing_deg: int
    duration_s: float
    start_time: datetime
    end_time: datetime
    #elevation_gain: float
    #elevation_loss: float
    #wind_shelter_factor: float z. B. 0.3 im dichten Wald vs. 1.0 auf freiem Feld
    #surface: str z. B. "asphalt", "gravel", "trail"
