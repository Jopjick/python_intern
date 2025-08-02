from .models import Quote
from django.forms import ModelForm, TextInput, DateTimeInput, Textarea
from django.core.exceptions import ValidationError

class QuoteForm(ModelForm):
    class Meta:
        model = Quote
        fields = ['content', 'source', 'date']

        widgets = {
            "content": Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Текст цитаты'
            }),
            "source": TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Источник'
            }),
            "date": DateTimeInput(attrs={
                'class': 'form-control',
                'placeholder': 'Дата добавления'
            })
        }

    def clean(self):
        cleaned_data = super().clean()
        source = cleaned_data.get('source')
        content = cleaned_data.get('content')
        
        if Quote.objects.filter(source=source, content=content).exists():
            raise ValidationError("Такая запись уже существует!")
        elif source and Quote.objects.filter(source=source).count() >= 3:
            raise ValidationError("Максимум 3 записи с этим источником!")

        
        return cleaned_data