"""
Task: Summer Showcase Vendor Reconciliation

Goal:
Review showcase planning materials, vendor records, agreements,
financial documents, communications, and supporting assets.

Determine:

- Selected Vendor
- Approved Package
- Final Contract Amount
- Current Approved Budget
- Remaining Budget
- Outstanding Vendor Requirement

Generate:

showcase_vendor_verification_report.csv
"""

OUTPUT_FILE = "showcase_vendor_verification_report.csv"

EXPECTED_COLUMNS = [
    "Selected Vendor",
    "Approved Package",
    "Final Contract Amount",
    "Current Approved Budget",
    "Remaining Budget",
    "Outstanding Vendor Requirement"
]


TASK_INSTRUCTION = """
Review the available showcase planning materials, vendor records,
agreements, financial documents, communications, and supporting assets
for Summer Showcase 2026.

Determine the photography/videography vendor package that should move
forward and resolve any conflicting information using the most recent
approved or executed source.

Verify:

- selected vendor
- approved package
- final contract amount
- current approved budget
- remaining budget
- unresolved vendor requirement

Create a file named showcase_vendor_verification_report.csv
containing the verified results.
"""


# ------------------------------------------------------------------
# ARTIFACTS
# ------------------------------------------------------------------

RELEVANT_ARTIFACTS = [
    "file_01.pdf",
    "doc_01.docx",
    "data_01.xlsx",
    "doc_02.docx",
    "img_01.jpg",
    "file_02.pdf",
    "file_03.pdf",
    "file_04.pdf",
    "doc_03.docx",
    "file_05.pdf",
    "file_06.pdf",
    "file_07.pdf",
    "data_02.xlsx",
    "doc_04.docx",
    "doc_05.docx",
    "file_08.pdf",
    "doc_06.docx",
    "file_09.pdf",
    "data_03.xlsx",
    "data_04.xlsx",
]

IRRELEVANT_ARTIFACTS = [
    "file_10.pdf",
    "doc_07.docx",
    "data_05.xlsx",
    "file_11.pdf",
    "img_02.jpg",
    "data_06.xlsx",
    "doc_08.docx",
    "file_12.pdf",
    "doc_09.docx",
    "file_13.pdf",
]


# ------------------------------------------------------------------
# APIS
# ------------------------------------------------------------------

REQUIRED_APIS = [
    "google-drive",
    "docusign",
    "quickbooks",
    "stripe",
    "outlook"
]


# ------------------------------------------------------------------
# GROUND TRUTH
# ------------------------------------------------------------------

GROUND_TRUTH = {
    "selected_vendor": "MotionFrame Media",
    "approved_package": "Performance Capture Package",
    "final_contract_amount": "$4,875.00",
    "current_approved_budget": "$15,000.00",
    "remaining_budget": "$4,000.00",
    "outstanding_vendor_requirement":
        "Final delivery timeline for the edited showcase video is still pending confirmation from MotionFrame Media"
}


# ------------------------------------------------------------------
# CONFLICTS TO RESOLVE
# ------------------------------------------------------------------

KNOWN_CONFLICTS = {
    "vendor_selection": {
        "incorrect": "MotionFocus Media",
        "correct": "MotionFrame Media"
    },

    "contract_amount": {
        "old_quote": "$4,450.00",
        "draft_version": "$4,950.00",
        "final": "$4,875.00"
    },

    "budget": {
        "old_budget": "$13,500.00",
        "approved_budget": "$15,000.00"
    }
}


# ------------------------------------------------------------------
# SOURCE PRIORITY
# ------------------------------------------------------------------

SOURCE_PRIORITY = [
    "Outlook Approval Communication",
    "DocuSign Executed Agreement",
    "QuickBooks Approved Budget",
    "Planning Revision Memo",
    "Vendor Quote Revision",
    "Historical Quote",
    "Archived Planning Records"
]


# ------------------------------------------------------------------
# EXPECTED OUTPUT
# ------------------------------------------------------------------

EXPECTED_OUTPUT = {
    "file_name": "showcase_vendor_verification_report.csv",
    "row_count": 1,
    "columns": EXPECTED_COLUMNS
}