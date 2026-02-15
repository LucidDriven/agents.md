import fitz
import os

def create_dummy_pdf(filename, content):
    doc = fitz.open()
    page = doc.new_page()

    # Add text to the page
    y_position = 50
    for line in content:
        page.insert_text((50, y_position), line, fontsize=12)
        y_position += 20

    output_path = os.path.join("data/raw", filename)
    doc.save(output_path)
    print(f"Created {output_path}")

def main():
    if not os.path.exists("data/raw"):
        os.makedirs("data/raw")

    # Document 1: Financial Record
    content1 = [
        "CONFIDENTIAL",
        "Case No. 0:22-cv-00154",
        "Date: March 10, 2023",
        "",
        "Exhibit A-101",
        "Subject: Financial Transaction Report",
        "",
        "This document details the transfer of funds.",
        "Amount: ,250,000.00 was transferred on Line 60 of the ledger.",
        "Reference: Docket 169 filed in the previous hearing.",
    ]
    create_dummy_pdf("financial_record.pdf", content1)

    # Document 2: Trademark Filing
    content2 = [
        "UNITED STATES PATENT AND TRADEMARK OFFICE",
        "Date: January 15, 2024",
        "",
        "Exhibit B-202",
        "Notice of Publication",
        "",
        "The following mark has been registered.",
        "Serial No. 87654321",
        "Owner: Pawn America Investigation Group",
        "No financial liabilities found.",
    ]
    create_dummy_pdf("trademark_filing.pdf", content2)

    # Document 3: Court Order
    content3 = [
        "UNITED STATES DISTRICT COURT",
        "Case No. 0:22-cv-00154",
        "Docket 170",
        "",
        "ORDER",
        "",
        "The court hereby orders the seizure of assets.",
        "Referencing Exhibit O-108 from the plaintiff's submission.",
        "Total value estimated at 0,000.",
        "Signed,",
        "Judge Jane Doe",
    ]
    create_dummy_pdf("court_order.pdf", content3)

if __name__ == "__main__":
    main()
