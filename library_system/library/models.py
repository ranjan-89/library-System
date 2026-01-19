from django.db import models
from django.core.validators import EmailValidator
from django.urls import reverse
from django.utils import timezone

class Author(models.Model):
    """Model representing an author."""
    name = models.CharField(max_length=100, help_text="Enter the author's full name")
    email = models.EmailField(
        unique=True,
        validators=[EmailValidator(message="Please enter a valid email address.")],
        help_text="Author's email address (must be unique)"
    )
    bio = models.TextField(help_text="A short biography of the author")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('author-detail', args=[str(self.id)])


class Book(models.Model):
    """Model representing a book."""
    GENRE_CHOICES = [
        ('FIC', 'Fiction'),
        ('NFL', 'Non-Fiction'),
        ('SCF', 'Science Fiction'),
        ('FAN', 'Fantasy'),
        ('MYS', 'Mystery'),
        ('THR', 'Thriller'),
        ('HOR', 'Horror'),
        ('HIS', 'Historical'),
        ('BIO', 'Biography'),
        ('TEC', 'Technology'),
    ]

    title = models.CharField(max_length=200, help_text="Enter the book title")
    genre = models.CharField(
        max_length=3,
        choices=GENRE_CHOICES,
        help_text="Select a genre for this book"
    )
    published_date = models.DateField(help_text="Date when the book was published")
    author = models.ForeignKey(
        Author,
        on_delete=models.CASCADE,
        related_name='books',
        help_text="Select the author of this book"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-published_date', 'title']
        unique_together = ['title', 'author']

    def __str__(self):
        return f"{self.title} by {self.author.name}"

    def get_absolute_url(self):
        return reverse('book-detail', args=[str(self.id)])

    @property
    def is_available(self):
        """Check if the book is available for borrowing."""
        return not self.borrow_records.filter(return_date__isnull=True).exists()


class BorrowRecord(models.Model):
    """Model representing a book borrowing record."""
    user_name = models.CharField(max_length=100, help_text="Name of the person borrowing the book")
    book = models.ForeignKey(
        Book,
        on_delete=models.CASCADE,
        related_name='borrow_records',
        help_text="The book being borrowed"
    )
    borrow_date = models.DateField(help_text="Date when the book was borrowed")
    return_date = models.DateField(
        null=True,
        blank=True,
        help_text="Date when the book was returned (leave empty if not returned yet)"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-borrow_date']

    def __str__(self):
        return f"{self.user_name} borrowed {self.book.title} on {self.borrow_date}"

    def is_returned(self):
        """Check if the book has been returned."""
        return self.return_date is not None
    is_returned.boolean = True
    is_returned.short_description = 'Returned?'

    def days_borrowed(self):
        """Calculate the number of days the book has been borrowed."""
        if self.return_date:
            return (self.return_date - self.borrow_date).days
        return (timezone.now().date() - self.borrow_date).days
    days_borrowed.short_description = 'Days Borrowed'

    def get_absolute_url(self):
        return reverse('borrow-detail', args=[str(self.id)])
