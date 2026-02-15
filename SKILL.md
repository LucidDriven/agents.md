# Forensic-Dossier-Builder v2.0

**Status:** High-Fidelity Prototype / Conceptual
**Language:** Python 3.10+
**License:** Open Source / MIT
**Compliance:** FRCP, Sedona Principles, GDPR (Privacy-by-Design)

## Executive Summary
The **Forensic-Dossier-Builder (v2.0)** is a litigation-grade skill designed to transform voluminous, unstructured legal document sets (700+ files) into structured, court-admissible intelligence. It bridges the gap between raw data ingestion and legal insight by utilizing local AI for analysis while maintaining strict forensic integrity.

Unlike standard summarization tools, this builder operates on a "No-Black-Box" philosophy: every AI-generated insight is linked to a verified source ID with page/line citations, ensuring defensibility and adherence to e-discovery standards.

## Core Philosophy
* **Defensibility:** Prioritizes the creation of audit trails (Chain-of-Custody) and verifiable citations for every claim.
* **Privacy by Design:** Architected for local execution on air-gapped systems (using tools like Ollama or AgenticSeek) to protect sensitive client data.
* **Methodological Rigor:** Workflow is aligned with the Federal Rules of Civil Procedure (FRCP) and The Sedona Principles for Electronic Stored Information (ESI).

## Technical Architecture

### Core Dependencies
* **Runtime:** Python 3.10+
* **Local LLM Engine:** Ollama (Llama3), DeepSeek-Coder, or Hugging Face `legal-bert`.
* **OCR & Text Extraction:** `PyMuPDF` (fitz), `OCRmyPDF`, `Pytesseract`.
* **Forensic Integrity:** `Hashlib` (SHA-256 fingerprinting).
* **Data Structure & Graphing:** `Pandas`, `NetworkX` (entity relationships), `Mermaid.js`.
* **NLP & NER:** `spaCy` (specifically `en_core_web_sm` or legal-specific models).

### Directory Structure
```text
/forensic-dossier-builder
├── scripts/
│   ├── ingest.py       # Discovery, SHA-256 hashing, OCR, deduplication
│   ├── extract.py      # NER, predictive coding, fact mapping, entity linking
│   ├── gaps.py         # Risk assessment, "known unknowns" analysis
│   ├── synthesize.py   # Narrative generation, visualization, redaction
│   └── utils/          # Logging, config parsers, helper functions
├── configs/
│   ├── default.yaml    # Global settings (LLM endpoints, confidence thresholds)
│   └── theories/       # Legal theory configs (e.g., rico.yaml, negligence.yaml)
├── data/
│   ├── raw/            # Immutable source documents (read-only)
│   └── processed/      # JSON/Parquet intermediate files, OCR text blocks
├── references/         # Methodology statements, ethics guidelines
├── logs/               # Chain-of-Custody (CoC) audit trails
└── SKILL.md            # Documentation
```
