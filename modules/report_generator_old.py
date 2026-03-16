from jinja2 import Template
from weasyprint import HTML
import datetime


def generate_report(user_id, summary):

    template = open("templates/report_template.html").read()

    html = Template(template).render(data=summary)

    filename = f"users/{user_id}/reports/report_{datetime.datetime.now()}.pdf"

    HTML(string=html).write_pdf(filename)

    return filename