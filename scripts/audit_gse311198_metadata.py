from pathlib import Path
from urllib.request import Request, urlopen
import gzip
import hashlib
import re
import time

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/raw/GSE311198_metadata"
REPORT = ROOT / "results/reports/GSE311198_metadata_audit.txt"

FILES = {
    "family.soft.gz":
        "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE311nnn/GSE311198/soft/GSE311198_family.soft.gz",
    "series_matrix.txt.gz":
        "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE311nnn/GSE311198/matrix/GSE311198_series_matrix.txt.gz",
}

def download(url, destination):
    if destination.exists() and destination.stat().st_size > 0:
        print(f"Already exists: {destination.name}")
        return

    request = Request(url, headers={"User-Agent": "Krt8-ADI-Biology/1.0"})

    for attempt in range(3):
        try:
            with urlopen(request, timeout=90) as response:
                data = response.read()

            if not data:
                raise RuntimeError("Downloaded file is empty.")

            destination.write_bytes(data)
            print(f"Downloaded: {destination.name} ({len(data):,} bytes)")
            return

        except Exception:
            if attempt == 2:
                raise
            time.sleep(3)

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    REPORT.parent.mkdir(parents=True, exist_ok=True)

    for name, url in FILES.items():
        download(url, OUT / name)

    soft_path = OUT / "family.soft.gz"
    matrix_path = OUT / "series_matrix.txt.gz"

    with gzip.open(soft_path, "rt", encoding="utf-8", errors="replace") as f:
        soft = f.read()

    with gzip.open(matrix_path, "rt", encoding="utf-8", errors="replace") as f:
        matrix = f.read()

    gsm_ids = sorted(set(re.findall(r"^\^SAMPLE = (GSM\d+)", soft, re.M)))
    sample_titles = re.findall(r'^!Sample_title = "?(.+?)"?$', soft, re.M)
    sample_accessions = re.findall(r'^!Sample_geo_accession = (GSM\d+)$', soft, re.M)

    sample_blocks = re.split(r"(?=^\^SAMPLE = )", soft, flags=re.M)
    sample_details = []

    for block in sample_blocks:
        match = re.search(r"^\^SAMPLE = (GSM\d+)", block, re.M)
        if not match:
            continue

        gsm = match.group(1)
        title = re.search(r'^!Sample_title = "?(.+?)"?$', block, re.M)
        source = re.search(r'^!Sample_source_name_ch1 = (.+)$', block, re.M)
        characteristics = re.findall(
            r'^!Sample_characteristics_ch1 = (.+)$', block, re.M
        )
        relations = re.findall(
            r'^!Sample_relation = (.+)$', block, re.M
        )
        supplementary = re.findall(
            r'^!Sample_supplementary_file = (.+)$', block, re.M
        )

        sample_details.append({
            "GSM": gsm,
            "title": title.group(1) if title else "",
            "source": source.group(1) if source else "",
            "characteristics": characteristics,
            "relations": relations,
            "supplementary_files": supplementary,
        })

    matrix_gsms = re.findall(r"^!Sample_geo_accession\s+(.+)$", matrix, re.M)

    lines = [
        "GSE311198 METADATA AUDIT",
        "=" * 60,
        f"SOFT GSM records: {len(gsm_ids)}",
        f"Series Matrix sample accession lines: {len(matrix_gsms)}",
        "",
        "GSM ACCESSIONS:",
        *gsm_ids,
        "",
        "SAMPLE DETAILS:",
    ]

    for item in sample_details:
        lines.extend([
            "",
            f"GSM: {item['GSM']}",
            f"Title: {item['title']}",
            f"Source: {item['source']}",
            "Characteristics:",
            *[f"  - {x}" for x in item["characteristics"]],
            "Relations:",
            *[f"  - {x}" for x in item["relations"]],
            "Supplementary files:",
            *[f"  - {x}" for x in item["supplementary_files"]],
        ])

    lines.extend([
        "",
        "FILE CHECKSUMS:",
        f"SOFT SHA256: {hashlib.sha256(soft_path.read_bytes()).hexdigest()}",
        f"Matrix SHA256: {hashlib.sha256(matrix_path.read_bytes()).hexdigest()}",
        "",
        "IMPORTANT:",
        "- GEO record counts are metadata records, not automatically biological replicates.",
        "- A single GSM does not establish how many biological samples were multiplexed.",
        "- Inspect sample barcodes and EGFP status in the processed H5 before analysis.",
        "- No expression data were downloaded or modified in this step.",
    ])

    REPORT.write_text("\n".join(lines), encoding="utf-8")

    print("\n".join(lines))
    print(f"\nREPORT: {REPORT}")
    print("D20-A METADATA AUDIT COMPLETED.")

if __name__ == "__main__":
    main()
