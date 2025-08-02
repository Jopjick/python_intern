from django.shortcuts import render, redirect
from storage.models import Quote
from random import choices
from django.http import HttpResponse

def base(request):
    quotes = list(Quote.objects.all())
    weights = [quote.weight for quote in quotes]
    element = choices(quotes, weights=weights, k=1)[0]
    data = {
        'title': 'Главная страница',
        'element': element
    }
    element.number_of_views += 1
    element.save()
    return render(request, 'main/base.html', data)

def data(request):
    return render(request, 'main/data.html')

def like(request, quote_id):
    if request.method == 'POST':
        if 'like_button' in request.POST:
            quote = Quote.objects.get(id=quote_id)
            quote.number_of_likes += 1
            quote.save()
            return base(request)
    else:
        return HttpResponse("Ошибка", status=400)
    
def dislike(request, quote_id):
    if request.method == 'POST':
        if 'dislike_button' in request.POST:
            quote = Quote.objects.get(id=quote_id)
            quote.number_of_likes -= 1
            quote.save()
            return base(request)
    else:
        return HttpResponse("Ошибка", status=400)

 