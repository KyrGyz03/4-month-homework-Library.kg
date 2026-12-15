from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from django.utils import timezone
from book.models import Book
from book.forms import BookForm

from django.core.paginator import Paginator
from django.db.models import F
from django.views import generic

class SearchBook(generic.ListView):
    model = Book
    template_name = "book_list.html"
    context_object_name = 'book_list'

    def get_queryset(self):
        return self.model.objects.filter(title__icontains = self.request.GET.get('q'))

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["q"] = self.request.GET.get('q')
        return context
    
class CreateBook(generic.CreateView):
    form_class = BookForm
    template_name = 'create_book.html'
    success_url = '/'

    def form_valid(self, form):
        return super(CreateBook, self).form_valid(form = form)

class BookList(generic.ListView):
    template_name = 'book_list.html'
    model = Book
    paginate_by = 5
    context_object_name = 'book_list'

    def get_queryset(self):
        return self.model.objects.all().order_by('-id')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['blog_list'] = context['page_obj']
        return context

class BookDetail(generic.DetailView):
    template_name = 'book_detail.html'
    context_object_name = 'book_id'
    model = Book
    pk_url_kwarg = 'id'

    def get_object(self, queryset = None):
        obj = super().get_object(queryset)
        book_views = self.request.session.get('viewed_book', [])

        if obj not in book_views:
            self.model.objects.filter(pk = obj.pk).update(views = F('views')+1)
            book_views.append(obj.pk)
            self.request.session['viewed_book'] = book_views
            obj.refresh_from_db()
        return obj

    def get_context_data(self, **kwargs):
        context =  super().get_context_data(**kwargs)
        book = self.object
        context['previous_page'] = self.model.objects.filter(pk__lt = book.pk).order_by('-id').first()
        context['next_page'] = self.model.objects.filter(pk__gt = book.pk).order_by('id').first()
        return context
    
class UpdateBook(generic.UpdateView):
    template_name = 'update_book.html'
    context_object_name = 'book_id'
    form_class = BookForm
    success_url = '/'
    model = Book

    def get_object(self, queryset = None):
        book_id = self.kwargs.get('id')
        return get_object_or_404(self.model, id = book_id)

    def form_valid(self, form):
        return super(UpdateBook, self).form_valid(form = form)

class DeleteBook(generic.DeleteView):
    template_name = 'confirm_delete.html'
    model = Book
    context_object_name = 'book_id'
    success_url = '/'

    def get_object(self, **kwargs):
        book_id = self.kwargs.get('id')
        return get_object_or_404(self.model, id = book_id)

class Writers(generic.View):
    def get(self):
        return HttpResponse('Писатели, которые мне нравятся давно: <br>' \
        'Эрнест Хеммингуэй, Ричард Мэтисон, Брэм Стокер, Фрэнк Герберт<br>' \
        '<br>' \
        'Авторы, книги которых мне понравились из последнего чтива: <br>' \
        'Нил Гейман, Марк Аврелий, Данте Алигьери, Адам Грант, Антонина Гилева')

class About(generic.View):
    def get(self, request):
        return HttpResponse('<h1>Меня зовут Давлатбеков Байэль</h1> ' \
            '<h3>Это мой учебный проект. Она будет представлять псевдо-библиотеку</h3>')

class DateTime(generic.View):
    def get(self):
        now = timezone.localtime(timezone.now()).strftime('%d.%m.%Y %H:%M:%S')
        return HttpResponse(now)
