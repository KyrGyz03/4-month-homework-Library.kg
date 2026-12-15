from django.views import generic
from django.views import View
from django.db.models import Q
from .models import Comments, Genre, Movie
from .forms import MovieForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
# Create your views here.

class SearchMovie(generic.ListView):
    model = Movie
    template_name = "cinema/home.html"
    context_object_name = 'movies'

    def get_queryset(self):
        queryset = self.model.objects.all().order_by('-id')
        query = self.request.GET.get('q', '').strip()
        genre_id = self.request.GET.get('genre', '')

        if query:
            queryset = queryset.filter(name__icontains=query)
        if genre_id:
            queryset = queryset.filter(genre__id=genre_id)

        return queryset.distinct()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["q"] = self.request.GET.get('q')
        context["genres"] = Genre.objects.all().order_by('genre')
        return context
    
class AddMovie(generic.CreateView):
    template_name = 'cinema/add_movie.html'
    form_class = MovieForm
    success_url = reverse_lazy('home')

    def form_valid(self, form):
           return super(AddMovie, self).form_valid(form = form)


class AddCommentView(LoginRequiredMixin, View):
    login_url = reverse_lazy('login')

    def post(self, request, *args, **kwargs):
        movie = get_object_or_404(Movie, pk=request.POST.get('movie_id'))
        Comments.objects.create(
            movie_choice=movie,
            author=request.user,
            text=request.POST.get('text', ''),
            mark=request.POST.get('mark') or 10.0,
        )
        return redirect('home')


class Home(generic.ListView):
    template_name = 'cinema/home.html'
    context_object_name = 'movies'
    model = Movie

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['genres'] = Genre.objects.all().order_by('genre')
        return context

class MovieDetail(generic.DetailView):
    template_name = 'cinema/movie_detail.html'
    context_object_name = 'movie_id'
    model = Movie
    pk_url_kwarg = 'id'
    

class UpdateMovie(generic.UpdateView):
    template_name = 'cinema/update_movie.html'
    context_object_name = 'movie_id'
    form_class = MovieForm
    success_url = reverse_lazy('home')
    model = Movie

    def get_object(self, queryset = None):
        movie_id = self.kwargs.get('id')
        return get_object_or_404(self.model, id = movie_id)

    def form_valid(self, form):
        return super(UpdateMovie, self).form_valid(form = form)


class DeleteMovie(generic.DeleteView):
    model = Movie
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('home')
    http_method_names = ['post']

    def get_object(self, **kwargs):
        movie_id = self.kwargs.get('id')
        return get_object_or_404(self.model, id = movie_id)
    