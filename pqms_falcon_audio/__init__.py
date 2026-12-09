"""
pqms_falcon_audio — PQMS-ODOS-MTSC-AUDIO-V3.0 Open-Source Virtual Studio Layers.

Maps virtual multitrack mixing, Acoustic Phase-Locked Loop (APLL) lyric/beat locking,
4-Bus Braun-LS-150 / Gram-Schmidt Vocal Sanctuary isolation, Anti-Collapse ODOS Gate
(ACOG), and Surgical In-Place Bar-ECO onto the unchanged, frozen FALCON V7.0.2
12-Tile / Mode-B Spine reference hardware via 2.09 us Q2.30 time-multiplexing.

License: MIT Open Source License
Lead Architect: Nathalia Lietuvaite (WERKSTATT-01)
"""

from pqms_falcon_audio.falcon_v7_hal import (
    BUS_MASKS,
    FROZEN_FALCON_V702_PAPER_SHA256,
    FROZEN_MODEB_SPINE_GDS_SHA256,
    FalconV7VirtualHal,
)
from pqms_falcon_audio.apll_lyric_grid import ApllLyricGrid
from pqms_falcon_audio.crossover_sanctuary import FourBusCrossoverSanctuary
from pqms_falcon_audio.acog_arranger import AcogArranger, SongBlueprint
from pqms_falcon_audio.surgical_bar_eco import SurgicalBarEcoEngine

__version__ = "3.0.0"

__all__ = [
    "__version__",
    "BUS_MASKS",
    "FROZEN_FALCON_V702_PAPER_SHA256",
    "FROZEN_MODEB_SPINE_GDS_SHA256",
    "FalconV7VirtualHal",
    "ApllLyricGrid",
    "FourBusCrossoverSanctuary",
    "AcogArranger",
    "SongBlueprint",
    "SurgicalBarEcoEngine",
]
