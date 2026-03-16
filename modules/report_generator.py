from jinja2 import Template
from weasyprint import HTML

def generate_report(data):

    template = open("templates/report_template.html").read()

    html = Template(template).render(data=data)

    HTML(string=html).write_pdf("report.pdf")