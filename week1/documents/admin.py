from django.contrib import admin

<<<<<<< HEAD
from .models import Category, Document, Tag, User
=======
from .models import Category, Document, DocumentTag, Tag, User
>>>>>>> f4d1d73af6ba71b80c13b6f8b186e1a6cbd48e63


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ("fname", "lname", "email", "role", "created_at")
    list_filter = ("role",)
    search_fields = ("fname", "lname", "email")
    exclude = ("password_hash",)

    def has_add_permission(self, request):
        return False


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "created_at")
    search_fields = ("name",)


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
<<<<<<< HEAD
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "author",
        "category",
        "is_published",
        "created_at",
        "updated_at",
    )
    list_filter = ("category", "created_at")
    search_fields = ("title", "body", "author__username")
    autocomplete_fields = ("author", "category", "tags")
=======
    list_display = ("name", "created_at")
    search_fields = ("name",)


class DocumentTagInline(admin.TabularInline):
    model = DocumentTag
    extra = 1


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ("title", "user", "category", "created_at", "updated_at")
    list_filter = ("category", "created_at")
    search_fields = ("title", "content", "user__email")
    autocomplete_fields = ("user", "category")
    inlines = [DocumentTagInline]
>>>>>>> f4d1d73af6ba71b80c13b6f8b186e1a6cbd48e63
