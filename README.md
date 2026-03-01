Mueller-Scraper: Unlocking Volume II
A specialized Python-based scraping tool designed to bypass the non-searchable, image-only format of the official Mueller Report (Volume II). This tool utilizes Optical Character Recognition (OCR) to extract specific legal evidence regarding the "Three Elements" of Obstruction of Justice.

🔍 Overview
The official DOJ release of the Report on the Investigation into Russian Interference in the 2016 Presidential Election was famously released as a flattened PDF. This repository provides a containerized environment to:

Ingest the high-resolution image-based PDF.

Process pages using Tesseract OCR.

Filter for "Three Element" analysis (Obstructive Act, Nexus, and Corrupt Intent).

Generate a Markdown-ready draft for publication on platforms like Substack.

🛠️ Tech Stack
Language: Python 3.11

Containerization: Docker (Debian Slim)

OCR Engine: Tesseract 5.0

Libraries: pdfplumber, pytesseract, pdf2image, pandas

🚀 Getting Started
Prerequisites
Docker Desktop installed and running.

The official report.pdf placed in the root directory.

Quick Start (The One-Liner)
Build the image and run the scraper in one go. This will sync the generated substack_draft.md to your local folder.

Bash
docker build -t mueller-scraper . && docker run --rm -v $(pwd):/app mueller-scraper
📊 Logic Flow
The scraper focuses on the Executive Summary of Volume II, specifically targeting the "Three Elements" framework used by the Special Counsel's office:

Obstructive Act: Identifies physical or verbal actions taken to impede.

Nexus: Maps the act to a specific pending grand jury or court proceeding.

Corrupt Intent: Scans for evidence of improper motive.

📂 Project Structure
Plaintext
.
├── Dockerfile              # System dependencies (Tesseract, Poppler)
├── requirements.txt        # Python dependencies
├── scrape_to_substack.py   # Core OCR and extraction logic
├── mueller_report.pdf      # (User provided) The source PDF
└── substack_draft.md       # Generated output (OCR results)
📝 Output Example
The tool produces a structured Markdown file ready for Substack:

Evidence: Corrupt Intent
Page 214

"...Substantial evidence indicates that the President's efforts to have McGahn write a denial were intended to prevent the Special Counsel from obtaining evidence..."
