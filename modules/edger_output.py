from dataclasses import dataclass
from pathlib import Path


@dataclass
class EdgeROutput:
    directory: Path
    normalized: Path
    deg: Path
    plots: Path