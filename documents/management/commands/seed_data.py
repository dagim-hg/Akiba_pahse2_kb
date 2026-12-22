from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.utils.text import slugify
from documents.models import Category, Tag, Document
import random


class Command(BaseCommand):
    help = "Seed the database with sample knowledge base data"

    def handle(self, *args, **kwargs):
        self.stdout.write("Starting database seeding...")
        category_names = [
            "Python",
            "Django",
            "Databases",
            "APIs",
            "Web Development",
        ]

        categories = []

        for name in category_names:
            category, created = Category.objects.get_or_create(
                name=name
            )
            categories.append(category)

        self.stdout.write(
            self.style.SUCCESS("5 categories created or already exist.")
        )


        tag_names = [
            "beginner",
            "advanced",
            "tutorial",
            "troubleshooting",
            "installation",
            "authentication",
            "security",
            "performance",
            "database",
            "deployment",
        ]

        tags = []

        for name in tag_names:
            tag, created = Tag.objects.get_or_create(
                name=name
            )
            tags.append(tag)

        self.stdout.write(
            self.style.SUCCESS("10 tags created or already exist.")
        )



        User = get_user_model()

        authors = []

        for i in range(1, 6):
            username = f"author{i}"

            user, created = User.objects.get_or_create(
                username=username,
                defaults={
                    "email": f"author{i}@example.com"
                }
            )

            if created:
                user.set_password("SamplePassword123!")
                user.save()

            authors.append(user)

        self.stdout.write(
            self.style.SUCCESS("5 authors created or already exist.")
        )




        titles = [
            "Getting Started with Python",
            "Introduction to Django",
            "Understanding PostgreSQL",
            "Building REST APIs",
            "Python Functions Explained",
            "Working with Django Models",
            "Understanding Database Relationships",
            "How Authentication Works",
            "Improving Application Performance",
            "Deploying a Django Application",
        ]

        bodies = [
            "This guide explains the basic concepts and practical steps.",
            "Learn how to build applications using these techniques.",
            "This document provides useful examples for beginners.",
            "Explore common problems and how to solve them.",
            "Follow these instructions to improve your development skills.",
        ]

        documents = []

        for i in range(1, 1001):
            base_title = random.choice(titles)
            title = f"{base_title} - Guide {i}"

            document = Document.objects.create(
                title=title,
                slug=slugify(title),
                body=random.choice(bodies),
                author=random.choice(authors),
                category=random.choice(categories),
                is_published=random.choice([True, False]),
                views=random.randint(0, 500),
            )

            selected_tags = random.sample(tags, k=random.randint(1, 3))
            document.tags.set(selected_tags)

            documents.append(document)

        self.stdout.write(
            self.style.SUCCESS("1,000 documents created successfully!")
        )