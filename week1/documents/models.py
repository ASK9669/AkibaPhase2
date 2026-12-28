<<<<<<< HEAD
from django.conf import settings
=======
>>>>>>> f4d1d73af6ba71b80c13b6f8b186e1a6cbd48e63
from django.db import models


class User(models.Model):
    class Role(models.TextChoices):
        ADMIN = "admin", "Admin"
        EDITOR = "editor", "Editor"
        USER = "user", "User"

    fname = models.CharField(max_length=100)
    lname = models.CharField(max_length=100)
    email = models.EmailField(max_length=255, unique=True)
    password_hash = models.CharField(max_length=255)
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.USER)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "users"
        ordering = ["lname", "fname"]

    def __str__(self):
        return f"{self.fname} {self.lname}"


class Category(models.Model):
<<<<<<< HEAD
    name = models.CharField(max_length=80, unique=True)
=======
    name = models.CharField(max_length=100, unique=True)
>>>>>>> f4d1d73af6ba71b80c13b6f8b186e1a6cbd48e63
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "categories"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Tag(models.Model):
<<<<<<< HEAD
    name = models.CharField(max_length=50, unique=True)
=======
    name = models.CharField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
>>>>>>> f4d1d73af6ba71b80c13b6f8b186e1a6cbd48e63

    class Meta:
        db_table = "tags"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Document(models.Model):
<<<<<<< HEAD
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    body = models.TextField()
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="documents",
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        related_name="documents",
        null=True,
        blank=True,
    )
    tags = models.ManyToManyField(
        Tag,
        related_name="documents",
    )
    is_published = models.BooleanField(default=False)
    views = models.PositiveIntegerField(default=0)
=======
    title = models.CharField(max_length=255)
    content = models.TextField()
    user = models.ForeignKey(User, on_delete=models.PROTECT, related_name="documents")
    category = models.ForeignKey(
        Category, on_delete=models.PROTECT, related_name="documents"
    )
    tags = models.ManyToManyField(Tag, through="DocumentTag", related_name="documents")
>>>>>>> f4d1d73af6ba71b80c13b6f8b186e1a6cbd48e63
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "documents"
        ordering = ["-created_at"]

    def __str__(self):
        return self.title
<<<<<<< HEAD
=======


class DocumentTag(models.Model):
    pk = models.CompositePrimaryKey("document_id", "tag_id")
    document = models.ForeignKey(Document, on_delete=models.CASCADE)
    tag = models.ForeignKey(Tag, on_delete=models.CASCADE)

    class Meta:
        db_table = "document_tags"
        indexes = [models.Index(fields=["tag"], name="document_tags_tag_idx")]
>>>>>>> f4d1d73af6ba71b80c13b6f8b186e1a6cbd48e63
