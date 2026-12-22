from documents.models import Document, Category, Tag
from django.db.models import Q, F, Count, Avg


# 1. Retrieve all documents
all_documents = Document.objects.all()

print("All documents:", all_documents.count())


# 2. Retrieve published documents
published_documents = Document.objects.filter(is_published=True)

print("Published documents:", published_documents.count())


# 3. Retrieve unpublished documents
unpublished_documents = Document.objects.filter(is_published=False)

print("Unpublished documents:", unpublished_documents.count())


# 4. Find documents with Django in the title
django_documents = Document.objects.filter(title__icontains="Django")

print("Documents with Django in title:", django_documents.count())


# 5. Retrieve the latest 10 documents
latest_documents = Document.objects.order_by("-created_at")[:10]

print("Latest 10 documents:")

for document in latest_documents:
    print(document.title, document.created_at)



# 6. Find documents with more than 100 views
popular_documents = Document.objects.filter(views__gt=100)

print("Documents with more than 100 views:", popular_documents.count())


# 7. Find documents with zero views
unviewed_documents = Document.objects.filter(views=0)

print("Documents with zero views:", unviewed_documents.count())



# 8. Retrieve documents in the Django category
django_category_documents = Document.objects.filter(
    category__name="Django"
)

print(
    "Documents in Django category:",
    django_category_documents.count()
)

# 9. Count all published documents
published_count = Document.objects.filter(
    is_published=True
).count()

print("Total published documents:", published_count)



# 10. Find documents with Django in title OR body
django_search = Document.objects.filter(
    Q(title__icontains="Django") |
    Q(body__icontains="Django")
)

print("Documents with Django in title or body:", django_search.count())


# 11. Increase every document's views by 1
updated_documents = Document.objects.update(
    views=F("views") + 1
)

print("Documents with views increased:", updated_documents)



# 12. Calculate total documents and average views
statistics = Document.objects.aggregate(
    total_documents=Count("id"),
    average_views=Avg("views")
)

print("Document statistics:", statistics)


# 13. Count documents in each category
category_statistics = Category.objects.annotate(
    document_count=Count("documents")
)

print("Documents per category:")

for category in category_statistics:
    print(category.name, category.document_count)