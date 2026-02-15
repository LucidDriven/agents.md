Forensic-Dossier-Builder
Forensic-Dossier-Builder v2.0
Status: High-Fidelity Prototype / Conceptual Language: Python 3.10+ License: Open Source / MIT Compliance: FRCP, Sedona Principles, GDPR (Privacy-by-Design)

Executive Summary
The Forensic-Dossier-Builder (v2.0) is a litigation-grade skill designed to transform voluminous, unstructured legal document sets (700+ files) into structured, court-admissible intelligence. It bridges the gap between raw data ingestion and legal insight by utilizing local AI for analysis while maintaining strict forensic integrity.

Unlike standard summarization tools, this builder operates on a "No-Black-Box" philosophy: every AI-generated insight is linked to a verified source ID with page/line citations, ensuring defensibility and adherence to e-discovery standards.

Core Philosophy
Defensibility: Prioritizes the creation of audit trails (Chain-of-Custody) and verifiable citations for every claim.
Privacy by Design: Architected for local execution on air-gapped systems (using tools like Ollama or AgenticSeek) to protect sensitive client data.
Methodological Rigor: Workflow is aligned with the Federal Rules of Civil Procedure (FRCP) and The Sedona Principles for Electronic Stored Information (ESI).
Technical Architecture
Core Dependencies
Runtime: Python 3.10+
Local LLM Engine: Ollama (Llama3), DeepSeek-Coder, or Hugging Face legal-bert.
OCR & Text Extraction: PyMuPDF (fitz), OCRmyPDF, Pytesseract.
Forensic Integrity: Hashlib (SHA-256 fingerprinting).
Data Structure & Graphing: Pandas, NetworkX (entity relationships), Mermaid.js.
NLP & NER: spaCy (specifically en_core_web_sm or legal-specific models).
Directory Structure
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

Workflow Phases
Phase 1: Ingestion, Forensic Indexing & Integrity
Objective: Establish a verifiable evidentiary foundation.
Key Operations:
Recursive directory scanning and file normalization.
SHA-256 Hashing to create digital fingerprints for tampering detection.
OCR Processing with confidence thresholds (re-scanning low-quality docs).
Deduplication to remove redundant files and reduce review load.
Output: manifest.json containing a verified catalog of all assets with hash values.
Phase 2: Fact Extraction & Granular Evidence Mapping
Objective: Convert unstructured text into a structured evidence database.
Key Operations:
NER (Named Entity Recognition): Uses spaCy to map persons, organizations, dates, and currency amounts.
Predictive Coding: Scores document relevance against active legal theories (e.g., RICO patterns).
Entity Linking: Uses NetworkX to build relationship graphs across documents.
Fact Extraction: AI extracts claims with certainty scores (1-5).
Output: Evidence Table (SourceID, PageNumber, LineReference, HumanReview_Status).
Phase 3: Gap Analysis & Risk Assessment
Objective: Identify "known unknowns" and mitigate spoliation risks.
Key Operations:
Timeline Analysis: Identifies missing periods in correspondence.
Contradiction Detection: Flags conflicting statements between depositions and documents.
Spoliation Alerts: Detects signs of deleted or missing evidence.
Discovery Targeting: Suggests third-party subpoena targets.
Output: Prioritized Discovery Action Plan (Risk Levels: Low to Critical).
Phase 4: Synthesis, Visualization & Production
Objective: Compile data into persuasive, accessible narratives.
Key Operations:
Narrative Construction: Generates hyperlinked dossiers with inline citations.
Visualization: Creates interaction graphs and timelines using Mermaid/NetworkX.
Redaction: Automated PII and privilege redaction via Regex/NER.
Export: Produces PDF reports and Load Files for platforms like Relativity/Everlaw.
Output: Final Dossier, Signed Methodology Statement, AI Prompt Audit Trail.
Operational Modes
The tool supports flexible execution modes via CLI arguments:

Full-Audit: Comprehensive analysis of every file (resource intensive).
Quick-Scan: Triage mode targeting the top 10% most relevant documents based on keyword density.
Privilege-Review: Focused exclusively on identifying PII and Attorney-Client communications.
Custom Theory: Targeted analysis based on YAML configurations (e.g., specific fraud patterns).
Implementation Guidance
Quick Start
To initialize the environment and run a basic audit:

# 1. Setup Environment
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 2. Configure Local LLM (e.g., Ollama)
# Edit configs/default.yaml to set "llm_endpoint": "http://localhost:11434"

# 3. Execute Workflow
python scripts/ingest.py --target /data/case_001
python scripts/extract.py --mode full-audit
python scripts/synthesize.py --format pdf

Python Library Usage Map
Library

Function

Usage Context

PyMuPDF / OCRmyPDF

Text Extraction

Handling scanned PDFs during Ingestion Phase.

spaCy

NER

Extracting Persons/Orgs for Evidence Mapping.

Pandas / NetworkX

Data Structuring

Building evidence tables and relationship graphs.

Hashlib

Security

SHA-256 fingerprinting for Chain-of-Custody.

Pytesseract

OCR

Fallback for complex image-based text.

Alignment with Legal Standards
The Forensic-Dossier-Builder is built to align with major e-discovery frameworks:

Standard

Description

Tool Implementation

FRCP Rule 34

Production of ESI

Ensures output is in "reasonably usable forms" (PDF/Markdown) with clear organization.

Sedona Principle 2

Proportionality

Predictive coding balances the cost/burden by filtering irrelevant documents automatically.

Sedona Principle 6

ESI Integrity

"No-Black-Box" rule ensures all AI outputs are verifiable; nothing is hallucinated without a Source ID.

Chain of Custody

Evidence Preservation

SHA-256 hashing at ingestion ensures data has not been altered during analysis.

Key Citations & Resources
The Sedona Principles, Third Edition - Best Practices for Electronic Document Production.
FRCP Rule 34 - Federal Rules regarding producing documents and ESI.
Predictive Coding in E-Discovery - Cornell Law scholarship on technology-assisted review.
Forensic Report Writing Best Practices - Standards for defensible reporting.
