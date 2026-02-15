import argparse
import os
import sys
import json
from datetime import datetime

# Add the parent directory to sys.path to import modules from utils
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from scripts.utils.logger import setup_logger
from scripts.utils.hashing import calculate_sha256
from scripts.utils.ocr import extract_text

def parse_arguments():
    parser = argparse.ArgumentParser(description="Forensic Dossier Builder - Ingestion Phase")
    parser.add_argument("--target", required=True, help="Path to the directory containing raw documents")
    parser.add_argument("--output", default="forensic-dossier-builder/data/processed/manifest.json", help="Path to the output manifest file")
    return parser.parse_args()

def main():
    args = parse_arguments()

    # Setup Logger
    log_dir = "forensic-dossier-builder/logs"
    os.makedirs(log_dir, exist_ok=True)
    logger = setup_logger("ingest", os.path.join(log_dir, f"ingest_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"))

    logger.info("Starting Ingestion Phase...")
    logger.info(f"Target Directory: {args.target}")

    if not os.path.exists(args.target):
        logger.error(f"Target directory not found: {args.target}")
        sys.exit(1)

    processed_files = []
    seen_hashes = {}

    # Statistics
    stats = {
        "total_files_scanned": 0,
        "processed": 0,
        "duplicates": 0,
        "errors": 0
    }

    for root, dirs, files in os.walk(args.target):
        for file in files:
            file_path = os.path.join(root, file)
            stats["total_files_scanned"] += 1

            try:
                # 1. Calculate Hash
                file_hash = calculate_sha256(file_path)

                # 2. Check for Duplicates
                if file_hash in seen_hashes:
                    logger.info(f"Duplicate found: {file_path} (same as {seen_hashes[file_hash]})")
                    stats["duplicates"] += 1
                    continue

                seen_hashes[file_hash] = file_path

                # 3. Extract Text
                logger.info(f"Processing: {file_path}")
                extracted_text = extract_text(file_path)

                # 4. Create Metadata Record
                record = {
                    "source_id": file_hash,  # Using hash as ID for simplicity/integrity
                    "original_filename": file,
                    "file_path": file_path,
                    "file_size": os.path.getsize(file_path),
                    "ingest_timestamp": datetime.now().isoformat(),
                    "content_hash": file_hash,
                    "extracted_text_snippet": extracted_text[:200] if extracted_text else "", # Store snippet for quick check
                    # In a real scenario, full text might go to a separate file or DB to keep manifest light
                    "full_text_path": f"forensic-dossier-builder/data/processed/{file_hash}.txt"
                }

                # Save full text to processed folder
                text_output_path = record["full_text_path"]
                with open(text_output_path, "w", encoding="utf-8") as f:
                    f.write(extracted_text)

                processed_files.append(record)
                stats["processed"] += 1

            except Exception as e:
                logger.error(f"Error processing {file_path}: {e}")
                stats["errors"] += 1

    # 5. Write Manifest
    output_dir = os.path.dirname(args.output)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(processed_files, f, indent=4)

    logger.info("Ingestion Phase Complete.")
    logger.info(f"Manifest saved to: {args.output}")
    logger.info(f"Statistics: {stats}")

if __name__ == "__main__":
    main()
