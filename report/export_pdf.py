import os

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
docx_path = os.path.join(root, "report", "Assignment5_Report.docx")
pdf_path = os.path.join(root, "report", "Assignment5_Report.pdf")

try:
    import win32com.client
except Exception as exc:
    print("PDF export NOT EXECUTED - win32com unavailable:", exc)
    raise SystemExit(0)

word = win32com.client.Dispatch("Word.Application")
word.Visible = False
document = word.Documents.Open(docx_path)
document.SaveAs(pdf_path, FileFormat=17)
document.Close()
word.Quit()
print(pdf_path)
