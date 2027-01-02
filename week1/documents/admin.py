from django.contrib import admin

from .models import Category, Document, DocumentTag, Tag, User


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
    list_display = ("name", "created_at")
    search_fields = ("name",)


class DocumentTagInline(admin.TabularInline):
    model = DocumentTag
    extra = 1


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "user",
        "category",
        "status",
        "display_tags",
        "created_at",
        "updated_at",
    )
    list_filter = ("status", "category", "tags", "created_at")
    search_fields = (
        "title",
        "content",
        "user__fname",
        "user__lname",
        "user__email",
        "category__name",
        "tags__name",
    )
    ordering = ("-created_at", "-pk")
    date_hierarchy = "created_at"
    autocomplete_fields = ("user", "category")
    inlines = [DocumentTagInline]

    @admin.display(description="Tags")
    def display_tags(self, obj):
        return ", ".join(obj.tags.values_list("name", flat=True)) or "—"
