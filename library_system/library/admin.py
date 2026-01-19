from django.contrib import admin
from django.utils import timezone
from .models import Author, Book, BorrowRecord


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'created_at', 'updated_at')
    search_fields = ('name', 'email', 'bio')
    list_filter = ('created_at', 'updated_at')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        (None, {
            'fields': ('name', 'email', 'bio')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


class BookInline(admin.TabularInline):
    model = Book
    extra = 0
    fields = ('title', 'genre', 'published_date')
    readonly_fields = ('created_at', 'updated_at')
    show_change_link = True


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'genre_display', 'published_date', 'created_at')
    list_filter = ('genre', 'published_date', 'created_at')
    search_fields = ('title', 'author__name', 'author__email')
    list_select_related = ('author',)
    readonly_fields = ('created_at', 'updated_at')
    date_hierarchy = 'published_date'
    
    def genre_display(self, obj):
        return obj.get_genre_display()
    genre_display.short_description = 'Genre'
    
    fieldsets = (
        ('Book Information', {
            'fields': ('title', 'author', 'genre', 'published_date')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


class BorrowRecordInline(admin.TabularInline):
    model = BorrowRecord
    extra = 0
    fields = ('book', 'user_name', 'borrow_date', 'return_date', 'is_returned')
    readonly_fields = ('is_returned', 'created_at', 'updated_at')
    show_change_link = True
    
    def is_returned(self, obj):
        return obj.return_date is not None
    is_returned.boolean = True
    is_returned.short_description = 'Returned?'


@admin.register(BorrowRecord)
class BorrowRecordAdmin(admin.ModelAdmin):
    list_display = ('book', 'user_name', 'borrow_date', 'return_date', 'is_returned', 'days_borrowed')
    list_filter = ('borrow_date', 'return_date')
    search_fields = ('book__title', 'user_name', 'book__author__name')
    list_select_related = ('book', 'book__author')
    readonly_fields = ('created_at', 'updated_at', 'days_borrowed')
    date_hierarchy = 'borrow_date'
    
    def is_returned(self, obj):
        return obj.return_date is not None
    is_returned.boolean = True
    is_returned.short_description = 'Returned?'
    
    def days_borrowed(self, obj):
        if obj.return_date:
            return (obj.return_date - obj.borrow_date).days
        return (timezone.now().date() - obj.borrow_date).days
    days_borrowed.short_description = 'Days Borrowed'
