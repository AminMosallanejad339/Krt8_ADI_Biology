from pathlib import Path
from urllib.request import urlopen
import hashlib

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/raw/GSE135893"
OUT.mkdir(parents=True, exist_ok=True)

FILES = {
    "GSE135893_IPF_metadata.csv.gz":
        "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE135nnn/GSE135893/suppl/GSE135893_IPF_metadata.csv.gz",
    "GSE135893_family.soft.gz":
        "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE135nnn/GSE135893/soft/GSE135893_family.soft.gz",
}

def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

for filename, url in FILES.items():
    path = OUT / filename

    if path.exists():
        print(f"EXISTS (not overwritten): {filename}")
        print(f"SHA256: {sha256(path)}")
        continue

    print(f"Downloading: {filename}")
    temp = path.with_suffix(path.suffix + ".part")

    try:
        with urlopen(url, timeout=120) as response, temp.open("wb") as f:
            while True:
                chunk = response.read(1024 * 1024)
                if not chunk:
                    break
                f.write(chunk)

        if temp.stat().st_size == 0:
            raise RuntimeError("Downloaded file is empty")

        temp.replace(path)
        print(f"DOWNLOADED: {filename}")
        print(f"Size: {path.stat().st_size:,} bytes")
        print(f"SHA256: {sha256(path)}")

    except Exception:
        if temp.exists():
            temp.unlink()
        raise

print("\nMetadata download completed.")
