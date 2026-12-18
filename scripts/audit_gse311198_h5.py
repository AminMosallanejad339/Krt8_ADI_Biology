from pathlib import Path
import tarfile
import hashlib
import urllib.request
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/GSE311198"
REPORT_DIR = ROOT / "results/reports"
REPORT = REPORT_DIR / "GSE311198_h5_audit.txt"

URL = (
    "https://ftp.ncbi.nlm.nih.gov/geo/series/"
    "GSE311nnn/GSE311198/suppl/GSE311198_RAW.tar"
)

ARCHIVE = RAW / "GSE311198_RAW.tar"
EXTRACT = RAW / "extracted"

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def download():
    RAW.mkdir(parents=True, exist_ok=True)

    if ARCHIVE.exists() and ARCHIVE.stat().st_size > 0:
        print("Archive already exists; reusing it.")
        return

    request = urllib.request.Request(
        URL, headers={"User-Agent": "Krt8-ADI-Biology/1.0"}
    )

    with urllib.request.urlopen(request, timeout=180) as response:
        with open(ARCHIVE, "wb") as out:
            while True:
                chunk = response.read(1024 * 1024)
                if not chunk:
                    break
                out.write(chunk)

    if ARCHIVE.stat().st_size == 0:
        raise RuntimeError("Downloaded archive is empty.")

def safe_extract():
    EXTRACT.mkdir(parents=True, exist_ok=True)

    with tarfile.open(ARCHIVE, "r:*") as tar:
        members = tar.getmembers()

        # Reject unsafe archive paths and links.
        for member in members:
            target = (EXTRACT / member.name).resolve()
            if not target.is_relative_to(EXTRACT.resolve()):
                raise RuntimeError(f"Unsafe archive path: {member.name}")
            if member.issym() or member.islnk():
                raise RuntimeError(f"Archive contains a link: {member.name}")

        print("\nARCHIVE CONTENTS:")
        for member in members:
            print(
                f"{member.name} | "
                f"{member.size:,} bytes | "
                f"{'file' if member.isfile() else 'other'}"
            )

        tar.extractall(EXTRACT, members=members)

    return [
        p for p in EXTRACT.rglob("*")
        if p.is_file() and p.suffix.lower() in {".h5ad", ".h5"}
    ]

def inspect_h5(path):
    lines = []
    lines.append(f"\nH5 FILE: {path.name}")
    lines.append(f"Size: {path.stat().st_size:,} bytes")
    lines.append(f"SHA256: {sha256(path)}")

    try:
        import anndata as ad
        import pandas as pd

        adata = ad.read_h5ad(path, backed="r")

        lines.append(f"AnnData shape: {adata.shape}")
        lines.append(f"X type: {type(adata.X).__name__}")
        lines.append(f"X dtype: {getattr(adata.X, 'dtype', 'unknown')}")
        lines.append(f"Layers: {list(adata.layers.keys())}")
        lines.append(f"Raw present: {adata.raw is not None}")
        lines.append(f"Obs columns: {list(adata.obs.columns)}")
        lines.append(f"Var columns: {list(adata.var.columns)}")

        lines.append("\nOBSERVATION METADATA:")
        for col in adata.obs.columns:
            series = adata.obs[col]
            lines.append(
                f"\n{col}: dtype={series.dtype}, "
                f"unique={series.nunique(dropna=False)}"
            )

            if series.nunique(dropna=False) <= 40:
                counts = series.value_counts(dropna=False)
                for value, count in counts.items():
                    lines.append(f"  {value}: {count}")

        lines.append("\nGENE METADATA:")
        for col in adata.var.columns:
            lines.append(
                f"{col}: dtype={adata.var[col].dtype}, "
                f"unique={adata.var[col].nunique(dropna=False)}"
            )

        lines.append("\nFIRST 30 OBS NAMES:")
        lines.extend(map(str, list(adata.obs_names[:30])))

        lines.append("\nFIRST 30 VAR NAMES:")
        lines.extend(map(str, list(adata.var_names[:30])))

        adata.file.close()

    except Exception as exc:
        lines.append(f"AnnData inspection failed: {type(exc).__name__}: {exc}")

        try:
            import h5py
            with h5py.File(path, "r") as f:
                lines.append("\nHDF5 ROOT STRUCTURE:")
                for key in f.keys():
                    obj = f[key]
                    lines.append(
                        f"{key}: {type(obj).__name__}"
                    )
        except Exception as h5_exc:
            lines.append(f"HDF5 inspection failed: {h5_exc}")

    return lines

def main():
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    print("Downloading GEO supplementary archive...")
    download()

    print(f"Archive size: {ARCHIVE.stat().st_size:,} bytes")
    print(f"Archive SHA256: {sha256(ARCHIVE)}")

    h5_files = safe_extract()

    lines = [
        "GSE311198 H5 AUDIT",
        "=" * 65,
        f"Archive: {ARCHIVE}",
        f"Archive size: {ARCHIVE.stat().st_size:,} bytes",
        f"Archive SHA256: {sha256(ARCHIVE)}",
        "",
        f"H5 files found: {len(h5_files)}",
    ]

    for path in h5_files:
        lines.extend(inspect_h5(path))

    if not h5_files:
        lines.append("No .h5 or .h5ad files found in archive.")

    lines.extend([
        "",
        "LIMITATIONS:",
        "- No expression analysis performed.",
        "- No normalization or filtering performed.",
        "- One GSM/SRA run does not establish biological replicate count.",
        "- EGFP group interpretation requires inspection of actual metadata.",
    ])

    REPORT.write_text("\n".join(lines), encoding="utf-8")

    print("\n".join(lines))
    print(f"\nREPORT: {REPORT}")
    print("D20-B H5 AUDIT COMPLETED.")

if __name__ == "__main__":
    main()
