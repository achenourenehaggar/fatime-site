import PyPDF2
import os

pdf_path = r"c:\Users\ache\Desktop\MTIC2\TP2\TP2___MTIC2_METHO_SITE_WEB.pdf"
output_path = r"c:\Users\ache\Desktop\MTIC2\TP2\pdf_content.txt"

def extract_text():
    try:
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
            
            with open(output_path, 'w', encoding='utf-8') as output:
                output.write(text)
        print(f"Text extracted successfully to {output_path}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    extract_text()
