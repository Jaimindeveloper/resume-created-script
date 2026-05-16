# Re-create the PDF file using standard characters only

# Create a new instance of FPDF class
pdf = FPDF(orientation='P', unit='mm', format='A4')
pdf.set_auto_page_break(auto=True, margin=15)
pdf.add_page()

# Set title
pdf.set_font("Arial", 'B', 16)
pdf.cell(0, 10, 'Jaimin P. Suthar - Resume', ln=True, align='C')

# Add contact details without special characters
pdf.set_font("Arial", '', 12)
pdf.cell(0, 10, 'B-2, Laxmi Park Society, B/H Pragati Krida Mandal, Near BPS School, Waghodia Road, Vadodara, Gujarat, India', ln=True)
pdf.cell(0, 10, 'Mobile: +91 898 009 7358 | +91 903 375 8083 | Email: jaimin.suthar12@gmail.com', ln=True)
pdf.cell(0, 10, 'GitHub: https://jaimindeveloper.github.io | LinkedIn: https://www.linkedin.com/in/jaimin-suthar12/', ln=True)

# Summary
pdf.ln(5)
pdf.set_font("Arial", 'B', 14)
pdf.cell(0, 10, 'Summary', ln=True)
pdf.set_font("Arial", '', 12)
summary_text = (
    "10+ years of experience in software development using SDLC and Agile methodologies. "
    "Skilled in project coordination, client communication, and time management. Strong expertise in backend "
    "and frontend technologies, database optimization, and cloud configurations. Leadership experience in managing "
    "project teams and coordinating with stakeholders."
)
pdf.multi_cell(0, 10, summary_text)

# Technical Skills
pdf.ln(5)
pdf.set_font("Arial", 'B', 14)
pdf.cell(0, 10, 'Technical Skills', ln=True)
pdf.set_font("Arial", '', 12)
tech_skills = (
    "Backend: PHP (Laravel, CodeIgniter, YII), Node.js, Python, Core & Advanced Java.\n"
    "Frontend: Angular, Vue.js, Express.js, JavaScript, jQuery.\n"
    "Database: MySQL, SQL Server, MongoDB.\n"
    "DevOps: Docker, Jenkins, AWS, Digital Ocean, CI/CD pipelines.\n"
    "Payment Gateway Integration: Stripe, PayPal, Apple Pay, Google Pay, WePay.\n"
    "Other Tools: Git, Jira, Bootstrap, CSS, HTML."
)
pdf.multi_cell(0, 10, tech_skills)

# Professional Experience
pdf.ln(5)
pdf.set_font("Arial", 'B', 14)
pdf.cell(0, 10, 'Professional Experience', ln=True)
pdf.set_font("Arial", '', 12)
experience = (
    "Project Lead\n"
    "Cygnet Infotech Pvt. Ltd. | Oct 2020 - Present\n"
    "- Leading health-related projects using Laravel, Angular, and Docker.\n"
    "- Managing client communication and project development using JIRA and Git.\n"
    "- Implemented CI/CD pipelines and 3rd-party integrations (e.g., Google Maps).\n\n"

    "Tech Lead & Product Developer\n"
    "Rockers Technologies (USA) | Jan 2017 - Oct 2020\n"
    "- Led a team of 7 PHP developers and 2 designers for product development.\n"
    "- Developed Peer-to-Peer lending applications using Laravel and Angular.\n"
    "- Implemented complex API integrations using SAP-based frameworks.\n\n"

    "Sr. PHP Developer & Web Designer\n"
    "MTAJ Solutions | Apr 2015 - Jan 2017\n"
    "- Worked on e-commerce platforms similar to Flipkart and Amazon using CodeIgniter.\n"
    "- Implemented wallet functionality, coupon codes, and advanced checkout processes.\n\n"

    "PHP Developer & Web Designer\n"
    "Aldiablos InfoTech Pvt. Ltd. | Jan 2014 - Apr 2015\n"
    "- Developed dynamic web applications using CodeIgniter and WordPress."
)
pdf.multi_cell(0, 10, experience)

# Key Projects
pdf.ln(5)
pdf.set_font("Arial", 'B', 14)
pdf.cell(0, 10, 'Key Projects', ln=True)
pdf.set_font("Arial", '', 12)
projects = (
    "Health Care System: Employee health improvement platform integrating smartwatch data, online counseling, and wellbeing tracking.\n"
    "Online Tax Return: SaaS-based tax return payment system with multi-role management.\n"
    "Loan Management System: Online lending platform enabling small-scale investments in loans.\n"
    "E-Commerce Platform: Developed features like cart, wishlist, checkout, and payment gateways."
)
pdf.multi_cell(0, 10, projects)

# Education
pdf.ln(5)
pdf.set_font("Arial", 'B', 14)
pdf.cell(0, 10, 'Education', ln=True)
pdf.set_font("Arial", '', 12)
education = (
    "Master of Computer Application (MCA), Gujarat Technology University, Ahmedabad (Expected: 2024)\n"
    "Bachelor of Computer Application (BCA), Hemchandracharya North Gujarat University (2011)"
)
pdf.multi_cell(0, 10, education)

# Certifications & Awards
pdf.ln(5)
pdf.set_font("Arial", 'B', 14)
pdf.cell(0, 10, 'Certifications & Awards', ln=True)
pdf.set_font("Arial", '', 12)
certifications = (
    "Laravel Certification - Udemy (2022)\n"
    "Angular Complete Guide - Udemy (2022)\n"
    "Outstanding Performance Award - MTAJ Solutions (2015)\n"
    "Advance WordPress Course Certificate - Udemy (2020)"
)
pdf.multi_cell(0, 10, certifications)

# Output the PDF file again
output_path = "/mnt/data/Jaimin_Suthar_Resume_One_Page_Final.pdf"
pdf.output(output_path)

output_path