import pdfplumber
import pandas as pd

def extract_transactions(pdf_file):
    """
    Extracts transactions from a PDF file.
    Assumes the PDF contains tables with transaction data.
    """
    all_data = []
    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            tables = page.extract_tables()
            for table in tables:
                if table:
                    # Filter out None values or handle them?
                    # pdfplumber returns None for empty cells sometimes, or empty strings.
                    # We keep the structure.
                    all_data.extend(table)

    if not all_data:
        return pd.DataFrame()

    # Convert to DataFrame
    # We try to identify the header row.
    # Simple heuristic: The first row of the first table is usually the header.

    # If we have multiple tables, usually the header is only on the first one, or repeated.
    # Let's assume the first row of all_data is the header.

    headers = all_data[0]

    # Clean headers: remove None or empty strings if any, though likely they are column names
    headers = [str(h).strip() if h else f"Column_{i}" for i, h in enumerate(headers)]

    df = pd.DataFrame(all_data[1:], columns=headers)

    # Remove rows that are exactly the same as header (if header is repeated on new pages)
    # This is a common case in multi-page bank statements
    if len(df) > 0:
         # Create a condition to filter out repeated headers
         # We compare the row values to the header names
         condition = df.apply(lambda row: all(str(row[col]).strip() == col for col in headers), axis=1)
         df = df[~condition]

    return df
