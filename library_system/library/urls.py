from django.urls import path
from . import views

app_name = 'library'

urlpatterns = [
    # Author URLs
    path('authors/', views.AuthorListView.as_view(), name='author-list'),
    path('authors/add/', views.AuthorCreateView.as_view(), name='author-add'),
    path('authors/<int:pk>/', views.AuthorDetailView.as_view(), name='author-detail'),
    path('authors/<int:pk>/update/', views.AuthorUpdateView.as_view(), name='author-update'),
    path('authors/<int:pk>/delete/', views.AuthorDeleteView.as_view(), name='author-delete'),
    
    # Book URLs
    path('books/', views.BookListView.as_view(), name='book-list'),
    path('books/add/', views.BookCreateView.as_view(), name='book-add'),
    path('books/<int:pk>/', views.BookDetailView.as_view(), name='book-detail'),
    path('books/<int:pk>/update/', views.BookUpdateView.as_view(), name='book-update'),
    path('books/<int:pk>/delete/', views.BookDeleteView.as_view(), name='book-delete'),
    
    # Borrow Record URLs
    path('borrows/', views.BorrowRecordListView.as_view(), name='borrow-list'),
    path('borrows/add/', views.BorrowRecordCreateView.as_view(), name='borrow-add'),
    path('borrows/<int:pk>/', views.BorrowRecordDetailView.as_view(), name='borrow-detail'),
    path('borrows/<int:pk>/update/', views.BorrowRecordUpdateView.as_view(), name='borrow-update'),
    path('borrows/<int:pk>/delete/', views.BorrowRecordDeleteView.as_view(), name='borrow-delete'),
    
    # Export
    path('export/', views.export_to_excel, name='export-excel'),
]
