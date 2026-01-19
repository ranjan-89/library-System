import openpyxl
from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import (
    ListView, CreateView, UpdateView, DeleteView, DetailView
)
from django.urls import reverse_lazy
from django.http import HttpResponse
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
from django.utils import timezone

from .models import Author, Book, BorrowRecord
from .forms import AuthorForm, BookForm, BorrowRecordForm

# Author Views
class AuthorListView(ListView):
    model = Author
    template_name = 'library/author_list.html'
    context_object_name = 'authors'
    paginate_by = 5
    
    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.GET.get('q')
        if search_query:
            queryset = queryset.filter(
                Q(name__icontains=search_query) |
                Q(email__icontains=search_query) |
                Q(bio__icontains=search_query)
            )
        return queryset.order_by('name')


class AuthorCreateView(CreateView):
    model = Author
    form_class = AuthorForm
    template_name = 'library/author_form.html'
    success_url = reverse_lazy('library:author-list')


class AuthorUpdateView(UpdateView):
    model = Author
    form_class = AuthorForm
    template_name = 'library/author_form.html'
    success_url = reverse_lazy('library:author-list')


class AuthorDetailView(DetailView):
    model = Author
    template_name = 'library/author_detail.html'
    context_object_name = 'author'


class AuthorDeleteView(DeleteView):
    model = Author
    template_name = 'library/author_confirm_delete.html'
    success_url = reverse_lazy('library:author-list')


# Book Views
class BookListView(ListView):
    model = Book
    template_name = 'library/book_list.html'
    context_object_name = 'books'
    paginate_by = 5
    
    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.GET.get('q')
        if search_query:
            queryset = queryset.filter(
                Q(title__icontains=search_query) |
                Q(author__name__icontains=search_query) |
                Q(genre__icontains=search_query)
            )
        return queryset.order_by('-published_date', 'title')


class BookCreateView(CreateView):
    model = Book
    form_class = BookForm
    template_name = 'library/book_form.html'
    success_url = reverse_lazy('library:book-list')


class BookUpdateView(UpdateView):
    model = Book
    form_class = BookForm
    template_name = 'library/book_form.html'
    success_url = reverse_lazy('library:book-list')


class BookDetailView(DetailView):
    model = Book
    template_name = 'library/book_detail.html'
    context_object_name = 'book'


class BookDeleteView(DeleteView):
    model = Book
    template_name = 'library/book_confirm_delete.html'
    success_url = reverse_lazy('library:book-list')


# BorrowRecord Views
class BorrowRecordListView(ListView):
    model = BorrowRecord
    template_name = 'library/borrow_list.html'
    context_object_name = 'borrow_records'
    paginate_by = 5
    
    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.GET.get('q')
        if search_query:
            queryset = queryset.filter(
                Q(user_name__icontains=search_query) |
                Q(book__title__icontains=search_query) |
                Q(book__author__name__icontains=search_query)
            )
        return queryset.order_by('-borrow_date')


class BorrowRecordCreateView(CreateView):
    model = BorrowRecord
    form_class = BorrowRecordForm
    template_name = 'library/borrow_form.html'
    success_url = reverse_lazy('borrow-list')

    def form_valid(self, form):
        book = form.cleaned_data['book']
        # Check if the book is already borrowed and not returned
        if BorrowRecord.objects.filter(book=book, return_date__isnull=True).exists():
            messages.error(self.request, f"{book.title} is already borrowed and not returned yet.")
            return self.form_invalid(form)
        return super().form_valid(form)


class BorrowRecordUpdateView(UpdateView):
    model = BorrowRecord
    form_class = BorrowRecordForm
    template_name = 'library/borrow_form.html'
    success_url = reverse_lazy('borrow-list')


class BorrowRecordDetailView(DetailView):
    model = BorrowRecord
    template_name = 'library/borrow_detail.html'
    context_object_name = 'borrow_record'


class BorrowRecordDeleteView(DeleteView):
    model = BorrowRecord
    template_name = 'library/borrow_confirm_delete.html'
    success_url = reverse_lazy('library:borrow-list')


def export_to_excel(request):
    """Export all data to an Excel file with multiple sheets."""
    # Create a workbook and add worksheets
    wb = openpyxl.Workbook()
    
    # Authors sheet
    authors_sheet = wb.active
    authors_sheet.title = "Authors"
    authors_sheet.append(["ID", "Name", "Email", "Bio"])
    
    authors = Author.objects.all().order_by('name')
    for author in authors:
        authors_sheet.append([
            author.id,
            author.name,
            author.email,
            author.bio
        ])
    
    # Books sheet
    books_sheet = wb.create_sheet("Books")
    books_sheet.append(["ID", "Title", "Author", "Genre", "Published Date"])
    
    books = Book.objects.select_related('author').all().order_by('-published_date', 'title')
    for book in books:
        books_sheet.append([
            book.id,
            book.title,
            str(book.author),
            book.get_genre_display(),
            book.published_date.strftime('%Y-%m-%d')
        ])
    
    # Borrow Records sheet
    borrow_sheet = wb.create_sheet("Borrow Records")
    borrow_sheet.append([
        "ID", "Book", "Borrower", "Borrow Date", "Return Date", "Status"
    ])
    
    borrow_records = BorrowRecord.objects.select_related('book').all().order_by('-borrow_date')
    for record in borrow_records:
        borrow_sheet.append([
            record.id,
            str(record.book),
            record.user_name,
            record.borrow_date.strftime('%Y-%m-%d'),
            record.return_date.strftime('%Y-%m-%d') if record.return_date else 'Not returned',
            'Returned' if record.return_date else 'Borrowed'
        ])
    
    # Auto-adjust column widths
    for sheet in wb.sheetnames:
        ws = wb[sheet]
        for column in ws.columns:
            max_length = 0
            column_letter = column[0].column_letter
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = (max_length + 2) * 1.2
            ws.column_dimensions[column_letter].width = min(adjusted_width, 50)
    
    # Create response
    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = 'attachment; filename=library_export.xlsx'
    wb.save(response)
    
    return response
