from pypdf import PdfReader

def load_pdf(file_path:str) -> str:
    reader =PdfReader(file_path)
    text = ""
    
    # got each and every page and bring the data
    # For loop go each and every pages
    # enumerate() add an index counter alongside each iterm for iteration
    for page_number, page in enumerate(reader.pages):
        # extract_text is an built in function to bring the data
        extracted =page.extract_text()
        if extracted:
            text += f"\n--page {page_number + 1 } --\n"
            text += extracted
    return text
