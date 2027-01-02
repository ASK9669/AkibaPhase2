from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from documents.models import Category, Document, DocumentTag, Tag, User


CATEGORIES = [
    ("Programming", "Programming languages, tools, and software development."),
    ("Web Development", "Building and maintaining web applications."),
    ("Databases", "Relational database design, SQL, and data management."),
    ("API & Architecture", "API design, service architecture, and security."),
    ("Quality Engineering", "Testing, code quality, and reliable delivery."),
]

TAGS = [
    "python",
    "django",
    "postgresql",
    "api",
    "software-engineering",
    "database-design",
    "authentication",
    "testing",
    "performance",
    "security",
    "sql",
    "deployment",
]

SAMPLE_AUTHORS = [
    ("Amina", "Otieno", "amina.otieno@example.com", "admin"),
    ("Brian", "Kamau", "brian.kamau@example.com", "editor"),
    ("Chloe", "Mwangi", "chloe.mwangi@example.com", "editor"),
    ("Daniel", "Njoroge", "daniel.njoroge@example.com", "user"),
    ("Fatima", "Hassan", "fatima.hassan@example.com", "user"),
]

TOPICS = [
    ("Practical Type Hints", "Use annotations to make function contracts clear and catch mismatched values with static checking."),
    ("Project Layout and Environments", "Keep application code organized, isolate dependencies, and document the setup needed to run the project."),
    ("Exceptions and Structured Logging", "Raise useful errors, preserve diagnostic context, and log failures without exposing secrets."),
    ("Data Modeling Patterns", "Represent domain facts clearly, enforce relationships, and choose constraints that protect valid application state."),
    ("Performance and Query Planning", "Measure real workloads, inspect query plans, and make targeted changes based on observed bottlenecks."),
    ("Reliable API Design", "Use predictable resource behavior, validate inputs, and document responses and compatibility expectations."),
    ("Authentication and Access Control", "Protect account data, verify identity safely, and check authorization at every sensitive boundary."),
    ("Testing and Continuous Delivery", "Combine focused tests with repeatable delivery checks to make changes easier to trust."),
    ("Deployment and Operations", "Keep configuration explicit, monitor application behavior, and make deployments repeatable."),
    ("Code Review and Maintenance", "Keep changes understandable, review edge cases, and update documentation when behavior changes."),
]

CATEGORY_TAGS = [
    ("python", "software-engineering", "testing"),
    ("django", "deployment", "security"),
    ("postgresql", "database-design", "sql", "performance"),
    ("api", "authentication", "security"),
    ("testing", "software-engineering", "deployment"),
]


class Command(BaseCommand):
    help = "Create repeatable sample categories, tags, authors, and documents."

    def add_arguments(self, parser):
        parser.add_argument(
            "--count",
            type=int,
            default=1000,
            help="Number of sample documents to create or refresh (default: 1000).",
        )

    @transaction.atomic
    def handle(self, *args, **options):
        count = options["count"]
        if count < 1:
            raise CommandError("--count must be at least 1.")

        categories = [
            Category.objects.update_or_create(
                name=name, defaults={"description": description}
            )[0]
            for name, description in CATEGORIES
        ]
        tags = [Tag.objects.get_or_create(name=name)[0] for name in TAGS]

        # Prefer the development database's authors; add safe sample accounts
        # only when needed to reach the requested variety.
        for fname, lname, email, role in SAMPLE_AUTHORS:
            if User.objects.count() >= 5:
                break
            User.objects.get_or_create(
                email=email,
                defaults={
                    "fname": fname,
                    "lname": lname,
                    "role": role,
                    "password_hash": "seed-only-no-login",
                },
            )
        authors = list(User.objects.order_by("id"))
        if not authors:
            raise CommandError("No authors are available to assign to documents.")

        existing_documents = {
            document.title: document
            for document in Document.objects.filter(
                title__startswith="Seeded Note "
            ).only("id", "title")
        }
        documents = []
        new_documents = []
        for index in range(1, count + 1):
            category_index = (index - 1) % len(categories)
            topic_index = (index - 1) % len(TOPICS)
            topic, body = TOPICS[topic_index]
            title = f"Seeded Note {index:04d}: {topic}"
            document = existing_documents.get(title)
            if document is None:
                document = Document(title=title)
                new_documents.append(document)
            document.content = (
                f"{body} This sample note ({index}) is assigned to "
                f"{categories[category_index].name} for browsing, filtering, "
                "and pagination exercises."
            )
            document.user = authors[(index - 1) % len(authors)]
            document.category = categories[category_index]
            document.status = Document.Status.choices[
                (index - 1) % len(Document.Status.choices)
            ][0]
            documents.append(document)

        # Stable titles make repeated runs update the same seed records without
        # relying on a uniqueness constraint or touching user-created records.
        for start in range(0, len(new_documents), 500):
            Document.objects.bulk_create(new_documents[start : start + 500])
        for start in range(0, len(documents), 500):
            Document.objects.bulk_update(
                documents[start : start + 500],
                ["content", "user", "category", "status"],
            )

        # Refresh newly inserted records with their assigned database IDs.
        inserted = {
            document.title: document
            for document in Document.objects.filter(
                title__startswith="Seeded Note "
            ).only("id", "title")
        }
        seeded = [inserted[document.title] for document in documents]
        DocumentTag.objects.filter(document__in=seeded).delete()
        links = []
        tag_ids = {tag.name: tag.id for tag in tags}
        for document in seeded:
            index = int(
                document.title.split(":", 1)[0].removeprefix("Seeded Note ")
            )
            category_index = (index - 1) % len(categories)
            for tag_name in CATEGORY_TAGS[category_index]:
                links.append(
                    DocumentTag(document=document, tag_id=tag_ids[tag_name])
                )
            # Rotate a further tag so documents have overlapping, varied tags.
            links.append(
                DocumentTag(document=document, tag=tags[(index - 1) % len(tags)])
            )
        DocumentTag.objects.bulk_create(links, ignore_conflicts=True, batch_size=1000)

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeded {len(categories)} categories, {len(tags)} tags, "
                f"{len(authors)} authors, and {len(seeded)} documents."
            )
        )
