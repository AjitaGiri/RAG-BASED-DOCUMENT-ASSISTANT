import pymupdf

def extract_text_from_pdf(file_bytes:bytes)->str:
    text=""

    with pymupdf.open(stream=file_bytes,filetype="pdf") as pdf:
        for page in pdf:
            text+=page.get_text()

    return text

def extract_text_from_txt(file_bytes:bytes)->str:
    return file_bytes.decode("utf-8")
