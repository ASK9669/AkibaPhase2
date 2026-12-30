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
    list_display = ("title", "user", "category", "created_at", "updated_at")
    list_filter = ("category", "created_at")
    search_fields = ("title", "content", "user__email")
    autocomplete_fields = ("user", "category")
    inlines = [DocumentTagInline]
