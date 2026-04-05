import os
from docx import Document
from markdownify import markdownify as md

def docx_to_markdown(docx_path, md_path):
    doc = Document(docx_path)
    html = ""
    for para in doc.paragraphs:
        html += f"<p>{para.text}</p>\n"
    for table in doc.tables:
        html += "<table>"
        for row in table.rows:
            html += "<tr>"
            for cell in row.cells:
                html += f"<td>{cell.text}</td>"
            html += "</tr>"
        html += "</table>\n"
    markdown = md(html)
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(markdown)
    print(f"Markdown file saved to {md_path}")

if __name__ == "__main__":
    docx_file = "input.docx"  # Place your DOCX file in the workspace and rename if needed
    md_file = "output.md"
    if os.path.exists(docx_file):
        docx_to_markdown(docx_file, md_file)
    else:
        print(f"{docx_file} not found. Please add your DOCX file and rerun.")
