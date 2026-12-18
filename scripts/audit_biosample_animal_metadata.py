
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlencode
from urllib.error import HTTPError, URLError
from xml.etree import ElementTree as ET
import csv
import re
import time

PROJECT = Path(__file__).resolve().parents[1]

INPUT_FILES = [
    PROJECT / "results/tables/replicate_audit/GSE141259_high_resolution_sample_details.csv",
    PROJECT / "results/tables/replicate_audit/GSE141259_high_resolution_GEO_samples.csv",
]

OUT = PROJECT / "results/tables/replicate_audit"
RAW = PROJECT / "data/raw/geo_official_audit"
REPORT = PROJECT / "results/reports/biosample_animal_metadata_report.txt"

SUMMARY_CSV = OUT / "biosample_summary.csv"
ATTRIBUTES_CSV = OUT / "biosample_all_attributes.csv"
STATUS_CSV = OUT / "biosample_fetch_status.csv"
XML_FILE = RAW / "GSE141259_biosample_metadata.xml"

SAMN = re.compile(r"SAMN\d+", re.I)

IDENTITY = re.compile(
    r"animal|mouse.?id|subject.?id|individual.?id|"
    r"organism.?id|donor.?id|specimen.?id",
    re.I,
)
REPLICATE = re.compile(r"replicate|replicat|biological.?rep", re.I)
POOL = re.compile(r"pool|pooled|pooling", re.I)


def request_bytes(url, attempts=4):
    last_error = None

    for attempt in range(attempts):
        try:
            req = Request(
                url,
                headers={"User-Agent": "Krt8-ADI-Biology metadata audit"}
            )
            with urlopen(req, timeout=60) as response:
                return response.read()

        except (HTTPError, URLError, TimeoutError, OSError) as exc:
            last_error = exc
            time.sleep(1.5 * (attempt + 1))

    raise RuntimeError(f"Request failed after {attempts} attempts: {last_error}")


def get_accessions():
    found = set()

    for path in INPUT_FILES:
        if not path.exists():
            print(f"WARNING: input file not found: {path}")
            continue

        with path.open(encoding="utf-8-sig", newline="") as handle:
            for row in csv.DictReader(handle):
                text = " ".join(str(v) for v in row.values() if v is not None)
                found.update(x.upper() for x in SAMN.findall(text))

    return sorted(found)


def search_one(accession):
    url = (
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?"
        + urlencode({
            "db": "biosample",
            "term": f"{accession}[Accession]",
            "retmode": "xml",
            "retmax": "5",
        })
    )

    root = ET.fromstring(request_bytes(url))
    return [
        item.text for item in root.findall(".//IdList/Id")
        if item.text
    ]


def fetch_batch(uids):
    url = (
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?"
        + urlencode({
            "db": "biosample",
            "id": ",".join(uids),
            "retmode": "xml",
        })
    )
    return request_bytes(url)


def write_csv(path, rows, columns):
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    RAW.mkdir(parents=True, exist_ok=True)
    REPORT.parent.mkdir(parents=True, exist_ok=True)

    accessions = get_accessions()
    print(f"Unique accessions found: {len(accessions)}")

    if not accessions:
        raise RuntimeError("No SAMN accessions found in input CSV files.")

    uid_to_accession = {}
    statuses = []

    # Search each accession independently.
    for index, accession in enumerate(accessions, 1):
        print(f"[{index}/{len(accessions)}] Searching {accession}")

        try:
            uids = search_one(accession)

            if len(uids) == 1:
                uid_to_accession[uids[0]] = accession
                statuses.append({
                    "biosample": accession,
                    "uid": uids[0],
                    "search_status": "found",
                    "fetch_status": "pending",
                    "error": "",
                })
            elif len(uids) == 0:
                statuses.append({
                    "biosample": accession,
                    "uid": "",
                    "search_status": "not_found",
                    "fetch_status": "not_attempted",
                    "error": "",
                })
            else:
                statuses.append({
                    "biosample": accession,
                    "uid": ";".join(uids),
                    "search_status": "multiple_results",
                    "fetch_status": "not_attempted",
                    "error": "More than one UID returned for exact accession",
                })

        except Exception as exc:
            statuses.append({
                "biosample": accession,
                "uid": "",
                "search_status": "error",
                "fetch_status": "not_attempted",
                "error": str(exc),
            })

        time.sleep(0.45)

    # Fetch records in small batches.
    uids = list(uid_to_accession.keys())
    fetched = {}

    for start in range(0, len(uids), 5):
        batch = uids[start:start + 5]
        print(f"Fetching batch {start // 5 + 1}: {len(batch)} records")

        try:
            xml_bytes = fetch_batch(batch)
            root = ET.fromstring(xml_bytes)

            for sample in root.findall(".//BioSample"):
                accession = sample.get("accession", "").upper()
                if accession:
                    fetched[accession] = sample

        except Exception as exc:
            print(f"Batch failed: {exc}")

        time.sleep(0.5)

    # Determine fetch status by accession, not just record count.
    for status in statuses:
        accession = status["biosample"]

        if accession in fetched:
            status["fetch_status"] = "retrieved"
        elif status["search_status"] == "found":
            status["fetch_status"] = "not_retrieved"

    # Build a combined XML file.
    combined_root = ET.Element("BioSampleSet")
    for accession in sorted(fetched):
        combined_root.append(fetched[accession])

    ET.ElementTree(combined_root).write(
        XML_FILE,
        encoding="utf-8",
        xml_declaration=True,
    )

    summaries = []
    attributes = []

    for accession, sample in sorted(fetched.items()):
        title = sample.findtext("./Description/Title", default="")
        organism = sample.findtext(
            "./Description/Organism/OrganismName",
            default="",
        )

        sample_attrs = []

        for attr in sample.findall(".//Attributes/Attribute"):
            name = (
                attr.get("harmonized_name")
                or attr.get("attribute_name")
                or attr.get("display_name")
                or "unnamed_attribute"
            )
            value = (attr.text or "").strip()

            item = {
                "biosample": accession,
                "attribute_name": name,
                "attribute_value": value,
            }
            attributes.append(item)
            sample_attrs.append(item)

        identity_hits = [
            f"{x['attribute_name']}={x['attribute_value']}"
            for x in sample_attrs
            if IDENTITY.search(x["attribute_name"])
        ]
        replicate_hits = [
            f"{x['attribute_name']}={x['attribute_value']}"
            for x in sample_attrs
            if REPLICATE.search(x["attribute_name"])
        ]
        pool_hits = [
            f"{x['attribute_name']}={x['attribute_value']}"
            for x in sample_attrs
            if POOL.search(x["attribute_name"])
        ]

        summaries.append({
            "biosample": accession,
            "title": title,
            "organism": organism,
            "n_attributes": len(sample_attrs),
            "identity_candidate_fields": " | ".join(identity_hits),
            "replicate_candidate_fields": " | ".join(replicate_hits),
            "pooling_candidate_fields": " | ".join(pool_hits),
            "all_attributes": " | ".join(
                f"{x['attribute_name']}={x['attribute_value']}"
                for x in sample_attrs
            ),
        })

    write_csv(
        SUMMARY_CSV,
        summaries,
        [
            "biosample", "title", "organism", "n_attributes",
            "identity_candidate_fields", "replicate_candidate_fields",
            "pooling_candidate_fields", "all_attributes",
        ],
    )

    write_csv(
        ATTRIBUTES_CSV,
        attributes,
        ["biosample", "attribute_name", "attribute_value"],
    )

    write_csv(
        STATUS_CSV,
        statuses,
        ["biosample", "uid", "search_status", "fetch_status", "error"],
    )

    retrieved = set(fetched)
    missing = sorted(set(accessions) - retrieved)

    identity_count = sum(
        bool(x["identity_candidate_fields"]) for x in summaries
    )
    replicate_count = sum(
        bool(x["replicate_candidate_fields"]) for x in summaries
    )
    pool_count = sum(
        bool(x["pooling_candidate_fields"]) for x in summaries
    )

    lines = [
        "GSE141259 BIOSAMPLE AUDIT — RETRIEVAL RETRY",
        "=" * 60,
        f"Input accessions: {len(accessions)}",
        f"Retrieved records: {len(retrieved)}",
        f"Missing records: {len(missing)}",
        f"Total attributes: {len(attributes)}",
        "",
        f"Records with possible identity fields: {identity_count}",
        f"Records with possible replicate fields: {replicate_count}",
        f"Records with possible pooling fields: {pool_count}",
        "",
        "MISSING ACCESSIONS:",
        ", ".join(missing) if missing else "None",
        "",
        "FETCH STATUS:",
    ]

    for item in statuses:
        lines.append(
            f"{item['biosample']}: "
            f"{item['search_status']} / {item['fetch_status']} "
            f"{item['error']}"
        )

    lines += [
        "",
        "IMPORTANT:",
        "A unique BioSample accession does not establish animal-level",
        "biological independence. Candidate fields require manual review.",
        "No expression data were modified and no cells were filtered.",
        "",
        f"Summary CSV: {SUMMARY_CSV}",
        f"Attributes CSV: {ATTRIBUTES_CSV}",
        f"Fetch status CSV: {STATUS_CSV}",
        f"Combined XML: {XML_FILE}",
    ]

    REPORT.write_text("\n".join(lines), encoding="utf-8")

    print()
    print("=== BIOSAMPLE RETRIEVAL SUMMARY ===")
    print(f"Input: {len(accessions)}")
    print(f"Retrieved: {len(retrieved)}")
    print(f"Missing: {len(missing)}")
    print(f"Identity candidate records: {identity_count}")
    print(f"Replicate candidate records: {replicate_count}")
    print(f"Pooling candidate records: {pool_count}")
    print(f"Report: {REPORT}")
    print("AUDIT COMPLETED.")


if __name__ == "__main__":
    main()
