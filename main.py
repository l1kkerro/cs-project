import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent / "src"))

from src import analysis
from src import numpy_module
from src import matplot_module