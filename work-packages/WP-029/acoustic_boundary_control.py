"""Legacy script launcher."""
from pathlib import Path
import runpy
if __name__ == "__main__":
    runpy.run_path(str(Path(__file__).resolve().parents[2] / "cosmological-model/04-computational-implementation/controls/acoustic_boundary_control.py"), run_name="__main__")
