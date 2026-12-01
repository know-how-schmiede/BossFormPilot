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
class BoreStep:
    diameter_mm: float
    depth_mm: float | None
    label: str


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
    insert_diameter_mm: float = 5.0
    insert_depth_mm: float = 4.0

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

    @property
    def target_depth_mm(self):
        if self.bore_mode not in ('blind', 'insert'):
            return 0.0
        return max(0.0, self.depth_mm - self.height_mm)

    @property
    def cuts_into_target(self):
        return self.target_depth_mm > 0

    @property
    def bore_steps(self):
        """Alle Tiefen ab Aufsatzoberseite; Sitz und Schraubenfreiraum getrennt."""
        if self.bore_mode == 'insert':
            return (
                BoreStep(self.insert_diameter_mm, self.insert_depth_mm, 'Einschmelzsitz'),
                BoreStep(self.bore_diameter_mm, self.depth_mm, 'Schraubenfreiraum'),
            )
        return (BoreStep(
            self.bore_diameter_mm,
            None if self.bore_mode == 'through_all' else self.cut_depth_mm,
            'Bohrung',
        ),)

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
            if not math.isfinite(self.depth_mm) or self.depth_mm <= 0:
                raise ValueError('Die Bohrungstiefe muss eine endliche Zahl größer als null sein.')
            if not has_target and self.depth_mm >= self.height_mm:
                raise ValueError(
                    'Ohne Zielkörper muss die Bohrungstiefe kleiner als die Aufsatzhöhe sein. '
                    'Wähle einen Zielkörper für eine tiefere Bohrung.'
                )
        if self.bore_mode == 'insert':
            if not math.isfinite(self.insert_diameter_mm) or not (
                self.bore_diameter_mm < self.insert_diameter_mm < self.top_diameter_mm
            ):
                raise ValueError(
                    'Der Einschmelzdurchmesser muss größer als der Bohrungsdurchmesser '
                    'und kleiner als der obere Außendurchmesser sein.'
                )
            if not math.isfinite(self.insert_depth_mm) or not 0 < self.insert_depth_mm < min(
                self.depth_mm, self.height_mm
            ):
                raise ValueError(
                    'Die Einschmelztiefe muss größer als null und kleiner als Bohrungstiefe und Aufsatzhöhe sein. '
                    'Beide Tiefen werden ab der Aufsatzoberseite gemessen.'
                )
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
