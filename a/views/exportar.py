import datetime
from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from django.template.loader import render_to_string
from weasyprint import HTML
import tempfile
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from a.models.texto import Texto
from docxtpl import DocxTemplate

def texto_export(request, texto_id):
    texto = get_object_or_404(Texto, pk = texto_id)
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition']='attachment; filename=A' + \
        str(datetime.datetime.now())+'.pdf'
    response['Content-Transfer-Encoding'] = 'binary'
    html_string= render_to_string('a/pdf_output.html', {'texto':texto})
    html = HTML(string = html_string)
    result = html.write_pdf()
    with tempfile.NamedTemporaryFile(delete=True) as output:
        output.write(result)
        output.flush()

        output=open(output.name,'rb')
        response.write(output.read())

    return(response)




