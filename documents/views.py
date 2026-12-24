from django.shortcuts import render

from .models import Document


def document_list(request):
    documents = Document.objects.select_related(
    "author",
    "category"
    ).prefetch_related("tags")[:10]

    return render(
        request,
        "documents/document_list.html",
        {"documents": documents}
    )
