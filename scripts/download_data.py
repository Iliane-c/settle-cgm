"""Download the Hall et al. 2018 data (via the GlucoBench repository) into data/hall/."""
import io
import urllib.request
import zipfile
from pathlib import Path

URL = "https://raw.githubusercontent.com/IrinaStatsLab/GlucoBench/main/raw_data.zip"
target = Path(__file__).resolve().parents[1] / "data" / "hall"
target.mkdir(parents=True, exist_ok=True)
with urllib.request.urlopen(URL) as response:
    archive = zipfile.ZipFile(io.BytesIO(response.read()))
(target / "hall.csv").write_bytes(archive.read("raw_data/hall.csv"))
print("saved", target / "hall.csv")
