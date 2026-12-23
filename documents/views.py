from django.shortcuts import render

from .models import Document


def document_list(request):
    documents = Document.objects.all()[:10]

    return render(
        request,
        "documents/document_list.html",
        {"documents": documents}
    )
