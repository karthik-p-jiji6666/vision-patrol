from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import os

workspace = r"d:\vision-patrol"
out_path = os.path.join(workspace, 'Seminar_Report_Template.docx')

doc = Document()
sect = doc.sections[0]
# A4 size
sect.page_height = Inches(11.69)
sect.page_width = Inches(8.27)
sect.top_margin = Inches(1)
sect.bottom_margin = Inches(1)
sect.left_margin = Inches(1.25)
sect.right_margin = Inches(1)

def add_paragraph(text, bold=False, size=12, align=WD_PARAGRAPH_ALIGNMENT.JUSTIFY, space_after=6):
    p = doc.add_paragraph()
    p.alignment = align
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(size)
    run.bold = bold
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.5
    return p

# Title page
p = doc.add_paragraph()
p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
run = p.add_run('\n\n\nSEMINAR REPORT\n\nOn\n\n')
run.font.name = 'Times New Roman'
run.font.size = Pt(14)
run.bold = True

run = p.add_run('TOPIC: _______________________________\n\nSubmitted by\n\n')
run.font.name = 'Times New Roman'
run.font.size = Pt(12)

run = p.add_run('Name: ______________________\nRegistration No.: ______________________\nBachelor of Technology in Computer Science and Engineering\n\nUnder the Supervision of\nName of the Faculty\nDesignation\n\n')
run.font.name = 'Times New Roman'
run.font.size = Pt(12)

run = p.add_run('LOVELY PROFESSIONAL UNIVERSITY PUNJAB\n(Month, Year)')
run.font.name = 'Times New Roman'
run.font.size = Pt(12)

doc.add_page_break()

add_paragraph('DECLARATION', bold=True, size=14, align=WD_PARAGRAPH_ALIGNMENT.CENTER, space_after=12)
add_paragraph(('I hereby declare that the seminar report titled "______________________________" submitted in partial fulfillment of the requirements for the award of the degree of Bachelor of Technology in Computer Science and Engineering is a record of my own work carried out during the academic session __________.\n\n'
               'I further declare that this report has not been submitted, either in part or in full, to any other institution or university for the award of any degree or diploma.\n\n'
               'I confirm that the content of this report is original and prepared by me. Any references used have been duly acknowledged. I also declare that the use of Artificial Intelligence (AI) tools, if any, has been minimal and the AI-generated content in this report is less than 10%, ensuring that the majority of the work reflects my own understanding and effort.\n\n'
               'I take full responsibility for the authenticity and originality of the work presented in this report.'), size=12, align=WD_PARAGRAPH_ALIGNMENT.JUSTIFY)

add_paragraph('Name of the Student: ______________________\nRegistration Number: ______________________\nCourse: ______________________\nSignature of the Student: ______________________\nDate: ______________________', size=12, align=WD_PARAGRAPH_ALIGNMENT.LEFT)

doc.add_page_break()
add_paragraph('Acknowledgements', bold=True, size=14, align=WD_PARAGRAPH_ALIGNMENT.LEFT)
add_paragraph('(Short paragraph thanking supervisor, lab, peers, etc.)', size=12, align=WD_PARAGRAPH_ALIGNMENT.JUSTIFY)

doc.add_page_break()
add_paragraph('Abstract', bold=True, size=14, align=WD_PARAGRAPH_ALIGNMENT.LEFT)
add_paragraph('Provide a 250–300 word summary: objective, approach, key results, main conclusion.', size=12, align=WD_PARAGRAPH_ALIGNMENT.JUSTIFY)
add_paragraph('Keywords: keyword1; keyword2; keyword3', size=12, align=WD_PARAGRAPH_ALIGNMENT.LEFT)

doc.add_page_break()
add_paragraph('Contents', bold=True, size=14, align=WD_PARAGRAPH_ALIGNMENT.LEFT)
add_paragraph('Table of Contents (auto-generate in Word). List of Figures. List of Tables.', size=12, align=WD_PARAGRAPH_ALIGNMENT.LEFT)

doc.add_page_break()
add_paragraph('Chapter-1: Introduction', bold=True, size=14, align=WD_PARAGRAPH_ALIGNMENT.LEFT)
add_paragraph('1.1 Title of the seminar topic', size=12)
add_paragraph('1.2 Background and importance of the topic', size=12)
add_paragraph('1.3 Objectives of the seminar', size=12)
add_paragraph('1.4 Brief overview of approach or methodology used to study the topic', size=12)
add_paragraph('1.5 Organization of the report', size=12)

doc.add_page_break()
add_paragraph('Chapter-2: Literature Review', bold=True, size=14)
add_paragraph('2.1 Introduction to relevant literature and scope of review', size=12)
add_paragraph('2.2 Thematic/chronological review of prior work', size=12)
add_paragraph('2.3 Critical analysis — gaps and how this work addresses them', size=12)
add_paragraph('2.4 Summary', size=12)

doc.add_page_break()
add_paragraph('Chapter-3: Conceptual Study / Seminar Work', bold=True, size=14)
add_paragraph('3.1 Core concepts and theoretical background', size=12)
add_paragraph('3.2 Description of models, algorithms, or system architecture', size=12)
add_paragraph('3.3 Workflow diagrams or conceptual frameworks (Figure 3.1, etc.)', size=12)
add_paragraph('3.4 Tools, platforms, datasets or technologies studied', size=12)
add_paragraph('3.5 Implementation details or worked examples', size=12)

doc.add_page_break()
add_paragraph('Chapter-4: Results and Discussion', bold=True, size=14)
add_paragraph('4.1 Experimental setup or evaluation methodology', size=12)
add_paragraph('4.2 Key observations and quantitative results (Table 4.1, Figure 4.1)', size=12)
add_paragraph('4.3 Conceptual comparisons or analysis', size=12)
add_paragraph('4.4 Interpretation of diagrams, tables, and figures', size=12)
add_paragraph('4.5 Discussion on advantages, limitations, and insights gained', size=12)

doc.add_page_break()
add_paragraph('Chapter-5: Conclusion and Future Scope', bold=True, size=14)
add_paragraph('5.1 Summary of seminar work and main conclusions', size=12)
add_paragraph('5.2 Major learning outcomes', size=12)
add_paragraph('5.3 Possible future developments, enhancements, or research directions', size=12)

doc.add_page_break()
add_paragraph('Professional Profile & Repository Details', bold=True, size=14)
add_paragraph('GitHub Project repository link(s): https://github.com/your-repo\nLinkedIn Profile Link: https://www.linkedin.com/in/your-profile', size=12)

doc.add_page_break()
add_paragraph('References', bold=True, size=14)
add_paragraph('Use a consistent citation style (IEEE recommended). Provide full bibliographic entries.', size=12)

doc.add_page_break()
add_paragraph('Appendices', bold=True, size=14)
add_paragraph('Appendix A: Additional tables/figures\nAppendix B: Full algorithm listings or extended proofs', size=12)

# Footer with page numbers
footer = sect.footer
p = footer.paragraphs[0]
p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
run = p.add_run()
fld = OxmlElement('w:fldChar')
fld.set(qn('w:fldCharType'), 'begin')
run._r.append(fld)
instr = OxmlElement('w:instrText')
instr.text = ' PAGE '
run._r.append(instr)
fld2 = OxmlElement('w:fldChar')
fld2.set(qn('w:fldCharType'), 'end')
run._r.append(fld2)

os.makedirs(workspace, exist_ok=True)
doc.save(out_path)
print('Created:', out_path)
