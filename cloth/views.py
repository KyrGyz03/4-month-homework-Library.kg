from django.shortcuts import render, get_object_or_404
from .models import Buyer
from django.views import generic
# Create your views here.

class BuyerList(generic.ListView):
    template_name = 'buyer_list.html'
    context_object_name = 'buyers'
    model = Buyer

    def get_queryset(self):
        buyers = Buyer.objects.all()
        for buyer in buyers:
            buyer.clothes_with_average = list(buyer.purchase.all())
            for cloth in buyer.clothes_with_average:
                total = 0
                count = 0
                for review in cloth.reviews.all():
                    total += review.mark
                    count += 1
                    cloth.avg_mark = total / count if count else None
        return buyers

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
