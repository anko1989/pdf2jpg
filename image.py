import os
import fitz
import tempfile
import streamlit as st
from pdf2docx import Converter

st.title("PDF 2 Image / DOCX Converter")

st.caption("Your PDF files are processed only for conversion."
           " No files are stored, shared, or retained after processing."
           )

st.caption("trust me :D")

tool = st.selectbox(
    "Select Conversion",
    [
        "PDF to JPG",
        "PDF to DOCX"
    ]
)

uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

# ======================
# PDF TO JPG
# ======================

if uploaded_file and tool == "PDF to JPG":

    pdf = fitz.open(
        stream=uploaded_file.read(),
        filetype="pdf"
    )

    for i in range(pdf.page_count):

        page = pdf.load_page(i)

        pix = page.get_pixmap(
            dpi=300,
            alpha=False
        )

        filename = f"page_{i+1}.png"

        pix.save(filename)

        st.image(
            filename,
            caption=f"Page {i+1}"
        )

        with open(filename, "rb") as file:

            st.download_button(
                label=f"Download Page {i+1}",
                data=file,
                file_name=filename,
                mime="image/png"
            )

        os.remove(filename)

# ======================
# PDF TO DOCX
# ======================

elif uploaded_file and tool == "PDF to DOCX":

    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".pdf"
    ) as pdf_file:

        pdf_file.write(uploaded_file.read())
        pdf_path = pdf_file.name

    docx_path = pdf_path.replace(
        ".pdf",
        ".docx"
    )

    with st.spinner("Converting PDF to DOCX..."):

        cv = Converter(pdf_path)
        cv.convert(docx_path)
        cv.close()

    with open(docx_path, "rb") as f:

        st.download_button(
            "Download DOCX",
            data=f,
            file_name="converted.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )

    os.remove(pdf_path)
    os.remove(docx_path)
