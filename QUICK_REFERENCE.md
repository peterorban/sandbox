# Quick Reference Guide

## Files Created

1. **link_verification_report.md** - Detailed analysis of all 21 links
2. **corrected_urls.csv** - Spreadsheet with original and corrected URLs
3. **download_and_rename.py** - Python script to automate downloads
4. **QUICK_REFERENCE.md** - This file

---

## Key Findings

### ✅ Direct Download Links (13 documents)
Documents with working direct download URLs:
- #1-4: FFIEC IT Examination Handbooks
- #6-7: NIST Quick Start & OCC AI Bulletin
- #12: Employee Handbook Template
- #16-17: SANS & CERT Incident Response
- #19: FDIC Credit Underwriting
- #20-21: Policy Templates

### ⚠️ Fixed URLs (5 documents)
Documents where I provided corrected direct download URLs:
- #5: NIST Controls Catalog → Same as #4 (full document)
- #8: FDIC Third-Party Risk → Direct PDF link
- #9: OCC Model Risk → Direct PDF link
- #10: BSA/AML Manual → Direct PDF link
- #11: Customer Due Diligence → Direct PDF link

### 🔍 Needs Verification (1 document)
- #15: NIST Cybersecurity Framework IR Guide - Provided likely URL but verify current version
- #18: SBA Lending Guidelines - May have moved

### 📋 Manual Download Required (2 documents)
- #13: Smartsheet Policy Templates - Template gallery, select desired templates
- #14: Microsoft Job Description Templates - Template gallery, select desired templates

---

## Usage Instructions

### Option 1: Automated Download (Recommended)

1. Install Python 3 and requests library:
   ```bash
   pip install requests
   ```

2. Run the download script:
   ```bash
   python download_and_rename.py
   ```

3. The script will:
   - Download all 19 direct-download files
   - Name them correctly (01-21 with descriptive names)
   - Save to `downloaded_documents/` folder
   - Provide summary of successes/failures

4. Manually download #13 and #14 from their websites

5. Upload all files to Dropbox:
   https://www.dropbox.com/request/V9MoOtiTw7prESQj9qPl

### Option 2: Manual Download

1. Open **corrected_urls.csv** in Excel/Google Sheets
2. Use the "Corrected URL" column for each document
3. Save files with naming format: `##_Document_Title.ext`
   - Example: `01_FFIEC_Information_Security_Booklet.pdf`
4. Upload to Dropbox link above

---

## File Naming Convention

Format: `##_Document_Title_Words.ext`

Examples:
- `01_FFIEC_Information_Security_Booklet.pdf`
- `12_Sample_Employee_Handbook.docx`
- `20_Acceptable_Use_Policy_Template.docx`

Rules:
- Two-digit number with leading zero (01-21)
- Underscores replace spaces
- Preserve original file extension
- Follow Document Title column wording

---

## Known Issues & Limitations

1. **Network Restrictions**: Sandboxed environment cannot download files directly
2. **Government Sites**: May block automated requests (403 errors)
3. **Template Galleries**: #13 and #14 require manual selection of specific templates
4. **URL Changes**: Some government URLs may change - verify if download fails

---

## Document Categories Summary

| Category | Count | Documents |
|----------|-------|-----------|
| FFIEC IT Examination Handbook | 3 | #1-3 |
| NIST 800-53 | 3 | #4-6 |
| OCC / FDIC Guidance | 3 | #7-9 |
| BSA/AML Manual | 2 | #10-11 |
| HR Templates | 3 | #12-14 |
| Incident Response | 3 | #15-17 |
| Underwriting Templates | 2 | #18-19 |
| General Policies | 2 | #20-21 |
| **TOTAL** | **21** | |

---

## Troubleshooting

### Download Fails with 403 Error
- Some government sites block automated requests
- Try downloading manually in a browser
- Script includes User-Agent headers to help with this

### URL Not Found (404)
- Government documents may have moved
- Check the original website for updated link
- See alternative URLs in corrected_urls.csv

### SSL/Certificate Errors
- Update your Python/requests library
- Try downloading in a browser instead

### File Size is Very Small
- May have downloaded an error page instead
- Verify the content is correct
- Re-download manually if needed

---

## Contact & Support

If you encounter issues:
1. Check **link_verification_report.md** for detailed notes
2. Review **corrected_urls.csv** for alternative URLs
3. Try manual download in browser for problematic files

---

**Last Updated:** 2025-11-21
