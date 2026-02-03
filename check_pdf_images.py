import PyPDF2

def get_pdf_info():
    pdf_path = r"c:\Users\ache\Desktop\MTIC2\TP2\TP2___MTIC2_METHO_SITE_WEB.pdf"
    try:
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            print(f"Pages: {len(reader.pages)}")
            for i, page in enumerate(reader.pages):
                if '/XObject' in page['/Resources']:
                    xObject = page['/Resources']['/XObject'].get_object()
                    for obj in xObject:
                        if xObject[obj]['/Subtype'] == '/Image':
                            print(f"Page {i+1}: Found image {obj}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    get_pdf_info()
