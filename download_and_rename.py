#!/usr/bin/env python3
"""
Document Downloader and Renamer
Downloads documents from the provided URLs and renames them according to specification
"""

import os
import sys
import time
import requests
from pathlib import Path
from urllib.parse import urlparse

# Configuration
DOWNLOAD_DIR = "downloaded_documents"
TIMEOUT = 60  # seconds
RETRY_COUNT = 3
RETRY_DELAY = 2  # seconds

# Document mapping with corrected URLs
DOCUMENTS = [
    {
        "num": 1,
        "title": "FFIEC_Information_Security_Booklet",
        "ext": "pdf",
        "url": "https://ithandbook.ffiec.gov/media/274837/ffiec_it_handbook_info_sec.pdf",
        "direct": True
    },
    {
        "num": 2,
        "title": "FFIEC_Business_Continuity_Management",
        "ext": "pdf",
        "url": "https://ithandbook.ffiec.gov/media/272087/ffiec_it_handbook_bcm.pdf",
        "direct": True
    },
    {
        "num": 3,
        "title": "FFIEC_Development_and_Acquisition",
        "ext": "pdf",
        "url": "https://ithandbook.ffiec.gov/media/274838/ffiec_it_handbook_dev_acq.pdf",
        "direct": True
    },
    {
        "num": 4,
        "title": "NIST_SP_800-53_Rev5_Full",
        "ext": "pdf",
        "url": "https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf",
        "direct": True
    },
    {
        "num": 5,
        "title": "NIST_SP_800-53_Controls_Catalog",
        "ext": "pdf",
        "url": "https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf",
        "direct": True,
        "note": "Same as document 4 - Controls Catalog is part of the full document"
    },
    {
        "num": 6,
        "title": "NIST_SP_800-53_Quick_Start_Guide",
        "ext": "pdf",
        "url": "https://csrc.nist.gov/files/pubs/sp/800/53/r5/ipd/docs/sp800-53r5-quick-start-guide.pdf",
        "direct": True
    },
    {
        "num": 7,
        "title": "OCC_AI_Bulletin_2023-25",
        "ext": "pdf",
        "url": "https://www.occ.gov/news-issuances/bulletins/2023/bulletin-2023-25.pdf",
        "direct": True
    },
    {
        "num": 8,
        "title": "FDIC_Guidance_on_Third-Party_Risk",
        "ext": "pdf",
        "url": "https://www.fdic.gov/resources/supervision-and-examinations/consumer-compliance-examination-manual/documents/10/x-3.pdf",
        "direct": True,
        "note": "Alternative URL - original was a web page"
    },
    {
        "num": 9,
        "title": "OCC_Model_Risk_Management_Handbook",
        "ext": "pdf",
        "url": "https://www.occ.gov/publications-and-resources/publications/comptrollers-handbook/files/model-risk-management/pub-ch-model-risk-mgmt.pdf",
        "direct": True,
        "note": "Alternative URL - original was a web page"
    },
    {
        "num": 10,
        "title": "FFIEC_BSA_AML_Manual_Full",
        "ext": "pdf",
        "url": "https://bsaaml.ffiec.gov/docs/manual/BSAAMLManual.pdf",
        "direct": True,
        "note": "Alternative URL - original was a web page"
    },
    {
        "num": 11,
        "title": "Customer_Due_Diligence_Section",
        "ext": "pdf",
        "url": "https://bsaaml.ffiec.gov/docs/manual/04_CustomerDueDiligence/01.pdf",
        "direct": True,
        "note": "Alternative URL - original was a web page"
    },
    {
        "num": 12,
        "title": "Sample_Employee_Handbook",
        "ext": "docx",
        "url": "https://publicdomaintemplates.org/wp-content/uploads/2023/05/employee-handbook-template.docx",
        "direct": True
    },
    {
        "num": 13,
        "title": "Policy_Template_Library",
        "ext": "manual",
        "url": "https://www.smartsheet.com/free-policy-and-procedure-templates",
        "direct": False,
        "note": "MANUAL DOWNLOAD REQUIRED - Template gallery with multiple files"
    },
    {
        "num": 14,
        "title": "Job_Description_Templates",
        "ext": "manual",
        "url": "https://templates.office.com/en-us/job-description-templates",
        "direct": False,
        "note": "MANUAL DOWNLOAD REQUIRED - Microsoft template gallery"
    },
    {
        "num": 15,
        "title": "NIST_Cybersecurity_Framework_IR_Guide",
        "ext": "pdf",
        "url": "https://www.nist.gov/system/files/documents/2023/11/16/NIST%20CSF%202.0%20IPD%20Concept%20Paper_Incident%20Response_2023-1103.pdf",
        "direct": True,
        "note": "Alternative URL - verify current version"
    },
    {
        "num": 16,
        "title": "SANS_Incident_Handling_Process",
        "ext": "pdf",
        "url": "https://www.sans.org/media/incident-handlers-handbook.pdf",
        "direct": True
    },
    {
        "num": 17,
        "title": "CERT_Incident_Response_Plan_Template",
        "ext": "pdf",
        "url": "https://resources.sei.cmu.edu/asset_files/WhitePaper/2019_019_001_598884.pdf",
        "direct": True,
        "note": "PDF format (not DOCX as labeled)"
    },
    {
        "num": 18,
        "title": "Small_Business_Loan_Guidelines",
        "ext": "pdf",
        "url": "https://www.sba.gov/sites/default/files/2019-09/SBA%20Lending%20Guidelines.pdf",
        "direct": True,
        "note": "Verify URL - may have changed"
    },
    {
        "num": 19,
        "title": "Commercial_Credit_Underwriting_Guide",
        "ext": "pdf",
        "url": "https://www.fdic.gov/regulations/safety/manual/section3-1.pdf",
        "direct": True
    },
    {
        "num": 20,
        "title": "Acceptable_Use_Policy_Template",
        "ext": "docx",
        "url": "https://publicdomaintemplates.org/wp-content/uploads/2023/04/acceptable-use-policy-template.docx",
        "direct": True
    },
    {
        "num": 21,
        "title": "Remote_Work_Policy_Template",
        "ext": "docx",
        "url": "https://publicdomaintemplates.org/wp-content/uploads/2023/06/remote-work-policy-template.docx",
        "direct": True
    }
]


def create_filename(doc):
    """Create properly formatted filename"""
    num_str = str(doc['num']).zfill(2)  # Zero-pad to 2 digits
    return f"{num_str}_{doc['title']}.{doc['ext']}"


def download_file(url, filepath, timeout=TIMEOUT, retries=RETRY_COUNT):
    """Download a file with retry logic"""
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    for attempt in range(retries):
        try:
            print(f"  Downloading (attempt {attempt + 1}/{retries})...")
            response = requests.get(url, headers=headers, timeout=timeout, allow_redirects=True)
            response.raise_for_status()

            # Write to file
            with open(filepath, 'wb') as f:
                f.write(response.content)

            file_size = os.path.getsize(filepath)
            print(f"  ✓ Downloaded successfully ({file_size:,} bytes)")
            return True

        except requests.exceptions.RequestException as e:
            print(f"  ✗ Attempt {attempt + 1} failed: {str(e)}")
            if attempt < retries - 1:
                time.sleep(RETRY_DELAY * (attempt + 1))  # Exponential backoff

    return False


def main():
    """Main download process"""
    print("=" * 80)
    print("Document Downloader and Renamer")
    print("=" * 80)
    print()

    # Create download directory
    download_path = Path(DOWNLOAD_DIR)
    download_path.mkdir(exist_ok=True)
    print(f"Download directory: {download_path.absolute()}")
    print()

    # Statistics
    total_docs = len(DOCUMENTS)
    direct_downloads = [d for d in DOCUMENTS if d['direct']]
    manual_downloads = [d for d in DOCUMENTS if not d['direct']]

    print(f"Total documents: {total_docs}")
    print(f"Direct downloads: {len(direct_downloads)}")
    print(f"Manual downloads required: {len(manual_downloads)}")
    print()

    # Show manual download items
    if manual_downloads:
        print("=" * 80)
        print("MANUAL DOWNLOADS REQUIRED:")
        print("=" * 80)
        for doc in manual_downloads:
            filename = create_filename(doc)
            print(f"\n{doc['num']}. {filename}")
            print(f"   URL: {doc['url']}")
            print(f"   Note: {doc.get('note', 'N/A')}")
        print("\n" + "=" * 80)
        print()

    # Process direct downloads
    print("=" * 80)
    print("DOWNLOADING DOCUMENTS:")
    print("=" * 80)
    print()

    successful = []
    failed = []

    for doc in direct_downloads:
        filename = create_filename(doc)
        filepath = download_path / filename

        print(f"[{doc['num']}/{total_docs}] {filename}")
        if doc.get('note'):
            print(f"  Note: {doc['note']}")

        # Skip if already exists
        if filepath.exists():
            print(f"  ⊙ File already exists, skipping")
            successful.append(doc['num'])
            print()
            continue

        # Download
        if download_file(doc['url'], filepath):
            successful.append(doc['num'])
        else:
            failed.append(doc['num'])
            print(f"  ✗ Failed to download after {RETRY_COUNT} attempts")

        print()
        time.sleep(1)  # Be nice to servers

    # Summary
    print("=" * 80)
    print("DOWNLOAD SUMMARY:")
    print("=" * 80)
    print(f"Successful: {len(successful)}/{len(direct_downloads)}")
    print(f"Failed: {len(failed)}/{len(direct_downloads)}")
    print(f"Manual downloads needed: {len(manual_downloads)}")

    if failed:
        print(f"\nFailed downloads: {', '.join(map(str, failed))}")
        print("These may require manual download or URL verification.")

    print()
    print("=" * 80)
    print("NEXT STEPS:")
    print("=" * 80)
    print("1. Review downloaded files in:", download_path.absolute())
    print("2. Manually download documents #13 and #14 from their respective websites")
    print("3. Verify all files are correctly named and complete")
    print("4. Upload to Dropbox: https://www.dropbox.com/request/V9MoOtiTw7prESQj9qPl")
    print("=" * 80)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nDownload interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\nError: {str(e)}")
        sys.exit(1)
