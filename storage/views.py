from django.shortcuts import render, redirect
from .models import Quote
from .forms import QuoteForm 
from django.views.generic import DetailView

class QuoteDetailView(DetailView):
    model = Quote
    template_name = 'storage/detail_view.html'
    context_object_name = 'full_quote'


def storage_home(request):
    info = {'title': 'Хранилище',
            'examples': Quote.objects.order_by('-number_of_likes')[:10]
            }
    return render(request, 'storage/storage_home.html', info)

def create(request):
    error = ''
    if request.method == 'POST':
        form = QuoteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
        else:
            error = list(form.errors.values())

    data = {
        'form': QuoteForm(),
        'error': error
    }
    return render(request, 'storage/create.html', data)

def not_copy(object, collection):
    for item in collection.all():
        print