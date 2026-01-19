from django import forms
from django.core.validators import EmailValidator
from django.utils import timezone
from .models import Author, Book, BorrowRecord

class AuthorForm(forms.ModelForm):
    """Form for creating and updating authors."""
    email = forms.EmailField(
        validators=[EmailValidator(message="Please enter a valid email address.")],
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'author@example.com',
        })
    )
    
    class Meta:
        model = Author
        fields = ['name', 'email', 'bio']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'bio': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }
        help_texts = {
            'email': 'A unique email address for the author.',
        }

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if Author.objects.filter(email=email).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError("An author with this email already exists.")
        return email


class BookForm(forms.ModelForm):
    """Form for creating and updating books."""
    class Meta:
        model = Book
        fields = ['title', 'author', 'genre', 'published_date']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'author': forms.Select(attrs={'class': 'form-control'}),
            'genre': forms.Select(attrs={'class': 'form-control'}),
            'published_date': forms.DateInput(
                attrs={
                    'class': 'form-control',
                    'type': 'date',
                }
            ),
        }

    def clean_published_date(self):
        published_date = self.cleaned_data.get('published_date')
        if published_date and published_date > timezone.now().date():
            raise forms.ValidationError("Published date cannot be in the future.")
        return published_date


class BorrowRecordForm(forms.ModelForm):
    """Form for creating and updating borrow records."""
    class Meta:
        model = BorrowRecord
        fields = ['user_name', 'book', 'borrow_date', 'return_date']
        widgets = {
            'user_name': forms.TextInput(attrs={'class': 'form-control'}),
            'book': forms.Select(attrs={'class': 'form-control'}),
            'borrow_date': forms.DateInput(
                attrs={
                    'class': 'form-control',
                    'type': 'date',
                }
            ),
            'return_date': forms.DateInput(
                attrs={
                    'class': 'form-control',
                    'type': 'date',
                }
            ),
        }

    def clean(self):
        cleaned_data = super().clean()
        borrow_date = cleaned_data.get('borrow_date')
        return_date = cleaned_data.get('return_date')
        
        if borrow_date and borrow_date > timezone.now().date():
            self.add_error('borrow_date', 'Borrow date cannot be in the future.')
            
        if return_date and return_date > timezone.now().date():
            self.add_error('return_date', 'Return date cannot be in the future.')
            
        if borrow_date and return_date and return_date < borrow_date:
            self.add_error('return_date', 'Return date cannot be before borrow date.')
            
        return cleaned_data
