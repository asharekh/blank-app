import streamlit as st
import pandas as pd
from transaction_extractor import extract_transactions

st.title("Bank Statement Transaction Extractor")

st.write(
    "Upload your bank statement PDF to extract transactions."
)

uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")

if uploaded_file is not None:
    try:
        with st.spinner('Extracting transactions...'):
            df = extract_transactions(uploaded_file)

        if not df.empty:
            st.success(f"Extracted {len(df)} transactions.")
            st.dataframe(df)

            # Offer download option
            csv = df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="Download data as CSV",
                data=csv,
                file_name='transactions.csv',
                mime='text/csv',
            )
        else:
            st.warning("No transactions found or could not extract tables from the PDF.")

    except Exception as e:
        st.error(f"An error occurred: {e}")
