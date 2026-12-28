from django.contrib import admin

from .models import Category, Document, Tag, User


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
