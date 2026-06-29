from fpdf import FPDF

def create_ats_resume(data):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)
    
    # Name
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, data['name'].upper(), ln=True, align='C')
    
    # Contact Info
    pdf.set_font("Arial", '', 10)
    contact = f"{data['email']} | {data['phone']} | {data['linkedin']}"
    pdf.cell(0, 5, contact, ln=True, align='C')
    pdf.ln(5)

    # Professional Summary
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "PROFESSIONAL SUMMARY", ln=True)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.set_font("Arial", '', 10)
    pdf.multi_cell(0, 5, data['summary'])
    pdf.ln(5)

    # Experience
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "WORK EXPERIENCE", ln=True)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.set_font("Arial", '', 10)
    pdf.multi_cell(0, 5, data['experience'])
    pdf.ln(5)

    # Skills
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "SKILLS", ln=True)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.set_font("Arial", '', 10)
    pdf.multi_cell(0, 5, data['skills'])

    filename = "Alpha_Resume.pdf"
    pdf.output(filename)
    return filename