from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from django.utils import timezone
from book.models import Book
from book.forms import BookForm

from django.core.paginator import Paginator
from django.db.models import F


def search_book(request):
    query = request.GET.get('q','')
    if query:
        book = Book.objects.filter(title__icontains = query)
    else: 
        return HttpResponse('Книга не найден')
    return render (request, 'book_list.html', {'book_list': book})


def create_book(request):
    if request.method == 'POST':
        form_obj = BookForm(request.POST, request.FILES)
        if form_obj.is_valid():
            form_obj.save()
            return redirect('/books/')
    else:
        form_obj = BookForm()
    return render(request, 'create_book.html', {'form': form_obj})

def book_list(request):
    if request.method == 'GET':
        book = Book.objects.all().order_by('-id')
        paginator_book = Paginator(book, 5)
        page = request.GET.get('page')
        page_obj = paginator_book.get_page(page)
    return render(request, 'book_list.html', {'book_list': page_obj})

def book_detail(request, id):
    if request.method == 'GET':
        book_id = get_object_or_404(Book, id = id)

        views_blog = request.session.get('viewed_blog', [])
        if id not in views_blog:
            book_id.views = F('views') + 1
            book_id.save()
            book_id.refresh_from_db()
        views_blog.append(id)
        request.session['viewed_blog'] = views_blog

        previous_blog = Book.objects.filter(id__gt=book_id.id).order_by('id').first()
        next_blog = Book.objects.filter(id__lt=book_id.id).order_by('-id').first()

    return render(request, 'book_detail.html', {'book_id': book_id, 
                                                'previous_blog': previous_blog, 
                                                'next_blog': next_blog,})

def update_book(request, id):
    book_id = get_object_or_404(Book, id = id)   
    if request.method =='POST':
        form_obj = BookForm(request.POST, request.FILES, instance=book_id)
        if form_obj.is_valid():
            form_obj.save
            return redirect('/books/')
    else:
        form_obj = BookForm(instance=book_id)
    return render(request, 'update_book.html', {'form': form_obj,
                                                    'book_id': book_id})
def delete_book(request, id):
    book_id = get_object_or_404(Book, id = id)
    book_id.delete()
    return redirect('/books/')

def about_me(request):
    if request.method == 'GET':
        return HttpResponse(
            '<h1>Меня зовут Давлатбеков Байэль</h1> ' \
            '<h3>Это мой учебный проект. Она будет представлять псевдо-библиотеку</h3>')

def writers(request):
    if request.method == 'GET':
        return HttpResponse('Писатели, которые мне нравятся давно: <br>' \
        'Эрнест Хеммингуэй, Ричард Мэтисон, Брэм Стокер, Фрэнк Герберт<br>' \
        '<br>' \
        'Авторы, книги которых мне понравились из последнего чтива: <br>' \
        'Нил Гейман, Марк Аврелий, Данте Алигьери, Адам Грант, Антонина Гилева')

def dateTime(request):
    if request.method == 'GET':
        # current_time = datetime.now().strftime('')
        now = timezone.localtime(timezone.now()).strftime('%d.%m.%Y %H:%M:%S')
        return HttpResponse(now)