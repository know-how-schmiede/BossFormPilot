"""Fusion-unabhängige Maße und Validierung; alle Längen in Millimetern."""

from dataclasses import dataclass
import math

SHAPES = ('cylinder', 'cone')
BORE_MODES = ('blind', 'through_boss', 'through_all', 'insert')
CONE_ANGLES = (15, 30, 45, 60)
POSITION_TOLERANCE_MM = 0.00001


def mm_to_cm(value):
    return value / 10.0


def cm_to_mm(value):
    return value * 10.0


@dataclass(frozen=True)
class BossParameters:
    shape: str = 'cylinder'
    height_mm: float = 8.0
    top_diameter_mm: float = 10.0
    angle_deg: float = 30.0
    bore_mode: str = 'blind'
    bore_diameter_mm: float = 3.2
    depth_mm: float = 6.0
    reverse: bool = False

    @property
    def base_diameter_mm(self):
        if self.shape == 'cylinder':
            return self.top_diameter_mm
        return self.top_diameter_mm + 2 * self.height_mm * math.tan(math.radians(self.angle_deg))

    @property
    def taper_radians(self):
        return -math.radians(self.angle_deg) if self.shape == 'cone' else 0.0

    @property
    def cut_depth_mm(self):
        return self.height_mm if self.bore_mode == 'through_boss' else self.depth_mm

    def validate(self, has_target=False):
        if self.shape not in SHAPES or self.bore_mode not in BORE_MODES:
            raise ValueError('Unbekannte Aufsatzform oder Bohrungsart.')
        for label, value in (
            ('Höhe', self.height_mm), ('Außendurchmesser', self.top_diameter_mm),
            ('Bohrungsdurchmesser', self.bore_diameter_mm),
        ):
            if not math.isfinite(value) or value <= 0:
                raise ValueError(f'{label} muss eine endliche Zahl größer als null sein.')
        if self.shape == 'cone' and self.angle_deg not in CONE_ANGLES:
            raise ValueError('Der Flankenwinkel muss 15°, 30°, 45° oder 60° betragen.')
        if self.bore_diameter_mm >= self.top_diameter_mm:
            raise ValueError('Die Bohrung muss kleiner als der obere Außendurchmesser sein.')
        if self.bore_mode in ('blind', 'insert'):
            if not math.isfinite(self.depth_mm) or not 0 < self.depth_mm < self.height_mm:
                raise ValueError('Die Bohrungs-/Sitztiefe muss größer als null und kleiner als die Aufsatzhöhe sein.')
        if self.bore_mode == 'through_all' and not has_target:
            raise ValueError('Durchgang durch Aufsatz und Grundkörper erfordert einen Zielkörper.')
        if not math.isfinite(self.base_diameter_mm):
            raise ValueError('Der berechnete Fußdurchmesser ist nicht endlich.')


def unique_position_indices(coordinates, tolerance_mm=POSITION_TOLERANCE_MM):
    """Dedupliziert räumlich gleiche Punkte und erhält ihre Reihenfolge."""
    if not math.isfinite(tolerance_mm) or tolerance_mm <= 0:
        raise ValueError('Die Positionstoleranz muss größer als null sein.')
    indices = []
    for index, point in enumerate(coordinates):
        if len(point) != 3 or not all(math.isfinite(value) for value in point):
            raise ValueError('Eine Skizzenposition enthält ungültige Koordinaten.')
        if not any(math.dist(point, coordinates[other]) <= tolerance_mm for other in indices):
            indices.append(index)
    return indices
