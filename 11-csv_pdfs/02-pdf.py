# PDF - Portable Document Format

import PyPDF2

folder_path_rel = "11-csv_pdfs/"

f = open(folder_path_rel+"Working_Business_Proposal.pdf", 'rb')
pdf_reader = PyPDF2.PdfReader(f)
print(len(pdf_reader.pages))

page_one = pdf_reader.pages[0]
page_one_text = page_one.extract_text()
print(page_one_text)

pdf_writer = PyPDF2.PdfWriter()
pdf_writer.add_page(page_one)
pdf_save = open(folder_path_rel+"NEW_Working_Business_Proposal.pdf", 'wb')
pdf_writer.write(pdf_save)

f.close()
pdf_save.close()

