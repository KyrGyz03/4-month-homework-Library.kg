from django.shortcuts import render, get_object_or_404
from .models import Buyer
# Create your views here.

def buyer_list(request):
    if request.method == 'GET':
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

        return render(request, 'buyer_list.html', {'buyers': buyers})
