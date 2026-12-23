from documents.models import Document
from django.db import connection, reset_queries


# 1. Reset previous query records
reset_queries()

# 2. Retrieve 10 documents
documents = Document.objects.all()[:10]

# 3. Access related objects
for document in documents:
    print(
        document.title,
        document.author.username,
        document.category.name if document.category else "No category",
        list(document.tags.all())
    )

# 4. Count database queries
print("Total database queries:", len(connection.queries))


# 5. Reset query records
reset_queries()

# 6. Retrieve documents with optimized relationships
documents = Document.objects.select_related(
    "author",
    "category"
).prefetch_related("tags")[:10]

# 7. Access related objects
for document in documents:
    print(
        document.title,
        document.author.username,
        document.category.name if document.category else "No category",
        list(document.tags.all())
    )

# 8. Count optimized database queries
print("Optimized database queries:", len(connection.queries))