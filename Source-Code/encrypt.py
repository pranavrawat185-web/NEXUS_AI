from pypdf import PdfReader, PdfWriter

def encrypt_pdf(input_file, output_file, password):
    reader = PdfReader(input_file)
    writer = PdfWriter()

    for page in reader.pages:
        writer.add_page(page)

    writer.encrypt(password)

    with open(output_file, "wb") as file:
        writer.write(file)

    print(f"\nEncrypted PDF saved as {output_file}")