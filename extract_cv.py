import fitz
doc = fitz.open("cv.pdf")
with open("cv_text.txt", "w", encoding="utf-8") as f:
    for page in doc:
        f.write(page.get_text())
        f.write("\n---PAGE BREAK---\n")
doc.close()
print("Done")
