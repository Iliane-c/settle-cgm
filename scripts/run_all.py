"""Run every module. Usage: python scripts/run_all.py"""
import runpy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
for script in sorted(HERE.glob("module*.py")):
    print(f"=== {script.stem}")
    runpy.run_path(str(script), run_name="__main__")
