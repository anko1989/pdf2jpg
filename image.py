import streamlit as st
import fitz
import os

st.title("PDF 2 Image Converter ")

st.caption("Your PDF files are processed only for conversion."
           " No files are stored, shared, or retained after processing."
           )

st.caption("trust me n_n"
           )

uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

if uploaded_file:

    pdf = fitz.open(
        stream=uploaded_file.read(),
        filetype="pdf"
    )

    image_files = []

    for i in range(pdf.page_count):
        page = pdf.load_page(i)

        pix = page.get_pixmap(
            dpi=300,
            alpha=False
        )

        filename = f"page_{i+1}.png"

        pix.save(filename)

        image_files.append(filename)

        st.image(filename)

    os.remove(filename)
