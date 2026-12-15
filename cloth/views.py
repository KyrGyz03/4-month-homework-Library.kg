from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from .forms import CommentForm
from .models import Buyer, Cloth
from django.views import generic
# Create your views here.

class ClothList(generic.ListView):
    template_name = 'cloth_list.html'
    context_object_name = 'clothes'
    model = Cloth

    @method_decorator(login_required(login_url='/login/'))
    def post(self, request, *args, **kwargs):
        cloth = get_object_or_404(Cloth, pk=request.POST.get('cloth_id'))
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.cloth_choice = cloth
            comment.save()
            return redirect(request.path)

        self.invalid_form = form
        self.invalid_cloth_id = cloth.pk
        return self.get(request, *args, **kwargs)

    def get_queryset(self):
        clothes = Cloth.objects.all()
        for cloth in clothes:
            total = 0
            count = 0
            for review in cloth.reviews.all():
                total += review.mark
                count += 1
                cloth.avg_mark = total / count if count else None
        return clothes

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        for cloth in context['clothes']:
            if getattr(self, 'invalid_cloth_id', None) == cloth.pk:
                form = self.invalid_form
            else:
                form = CommentForm(initial={'mark': 5.0})
            cloth.comment_form = form
        return context

class BuyerList(generic.ListView):
    template_name = 'buyer_list.html'
    context_object_name = 'buyers'
    model = Buyer

    def get_queryset(self):
        return self.model.objects.all().order_by('-id')



# def buyer_list(request):
#     if request.method == 'GET':
#         buyers = Buyer.objects.all()
#         for buyer in buyers:
            # buyer.clothes_with_average = list(buyer.purchase.all())

#             for cloth in buyer.clothes_with_average:
#                 total = 0
#                 count = 0

#                 for review in cloth.reviews.all():
#                     total += review.mark
#                     count += 1

#                 cloth.avg_mark = total / count if count else None

#         return render(request, 'buyer_list.html', {'buyers': buyers})
