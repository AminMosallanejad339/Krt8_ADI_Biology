from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
import gzip
import hashlib
import csv
import shutil
import sys

BASE_URL = (
    "https://ftp.ncbi.nlm.nih.gov/geo/series/"
    "GSE135nnn/GSE135893/suppl/"
)

OUT = Path("data/raw/GSE135893")
REPORT = Path("results/reports/GSE135893_download_manifest.csv")

FILES = [
    "GSE135893_genes.tsv.gz",
    "GSE135893_barcodes.tsv.gz",
    "GSE135893_matrix.mtx.gz",
]

CHUNK_SIZE = 8 * 1024 * 1024
MIN_FREE_MARGIN = 200 * 1024 * 1024


def sha256_file(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(CHUNK_SIZE), b""):
            h.update(chunk)
    return h.hexdigest()


def validate_gzip(path):
    with gzip.open(path, "rb") as f:
        while f.read(CHUNK_SIZE):
            pass
    return True


def get_remote_size(url):
    req = Request(url, method="HEAD")
    with urlopen(req, timeout=60) as response:
        return int(response.headers.get("Content-Length", 0))


def download_one(name):
    url = BASE_URL + name
    final_path = OUT / name
    part_path = OUT / (name + ".part")

    print(f"\n=== {name} ===", flush=True)

    if final_path.exists():
        print("Final file already exists; validating without overwriting.")
        validate_gzip(final_path)
        return {
            "file": name,
            "status": "already_present_validated",
            "bytes": final_path.stat().st_size,
            "sha256": sha256_file(final_path),
        }

    remote_size = get_remote_size(url)
    if remote_size <= 0:
        raise RuntimeError(f"Could not determine remote file size: {name}")

    free = shutil.disk_usage(OUT).free
    remaining = max(0, remote_size - (
        part_path.stat().st_size if part_path.exists() else 0
    ))

    if free < remaining + MIN_FREE_MARGIN:
        raise RuntimeError(
            f"Insufficient disk space for {name}. "
            f"Need approximately {remaining + MIN_FREE_MARGIN:,} bytes; "
            f"available {free:,} bytes."
        )

    offset = part_path.stat().st_size if part_path.exists() else 0

    if offset > remote_size:
        raise RuntimeError(
            f"Partial file is larger than remote file: {part_path}"
        )

    headers = {}
    if offset:
        headers["Range"] = f"bytes={offset}-"
        print(f"Resuming from byte {offset:,}.")

    req = Request(url, headers=headers)

    with urlopen(req, timeout=120) as response:
        status = response.status

        if offset and status == 206:
            mode = "ab"
            print("Server accepted resume request.")
        elif status == 200:
            mode = "wb"
            if offset:
                print("Server ignored Range; restarting this file.")
        else:
            raise RuntimeError(
                f"Unexpected HTTP status {status} for {name}"
            )

        written = offset if mode == "ab" else 0

        with part_path.open(mode) as out:
            while True:
                chunk = response.read(CHUNK_SIZE)
                if not chunk:
                    break
                out.write(chunk)
                written += len(chunk)

                if written % (50 * 1024 * 1024) < CHUNK_SIZE:
                    print(
                        f"Downloaded {written:,} / {remote_size:,} bytes",
                        flush=True,
                    )

    actual_size = part_path.stat().st_size
    if actual_size != remote_size:
        raise RuntimeError(
            f"Size mismatch for {name}: "
            f"expected {remote_size:,}, got {actual_size:,}. "
            "Partial file retained for resuming."
        )

    print("Checking gzip integrity...", flush=True)
    validate_gzip(part_path)

    digest = sha256_file(part_path)

    # Atomic rename within the same filesystem.
    part_path.replace(final_path)

    print(f"Validated: {final_path}")
    print(f"Size: {actual_size:,} bytes")
    print(f"SHA256: {digest}")

    return {
        "file": name,
        "status": "downloaded_and_validated",
        "bytes": actual_size,
        "sha256": digest,
    }


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    REPORT.parent.mkdir(parents=True, exist_ok=True)

    results = []

    for name in FILES:
        results.append(download_one(name))

    with REPORT.open("w", newline="") as f:
        writer = csv.DictWriter(
            f, fieldnames=["file", "status", "bytes", "sha256"]
        )
        writer.writeheader()
        writer.writerows(results)

    print("\n=== DOWNLOAD MANIFEST ===")
    for row in results:
        print(row)

    print(f"\nManifest saved: {REPORT}")


if __name__ == "__main__":
    try:
        main()
    except (HTTPError, URLError, OSError, RuntimeError, EOFError) as e:
        print(f"\nERROR: {e}", file=sys.stderr)
        sys.exit(1)
