from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from .models import RationShop


@login_required
def ration_shops(request):
    """
    Show list of ration shops with optional location filter
    """

    # Get selected location from dropdown
    selected_location = request.GET.get('location')

    # Get all unique locations from RationShop
    locations = (
        RationShop.objects
        .values_list('location', flat=True)
        .distinct()
        .order_by('location')
    )

    # Filter shops if location selected
    if selected_location:
        shops = RationShop.objects.filter(location=selected_location)
    else:
        shops = RationShop.objects.all()

    context = {
        'shops': shops,
        'locations': locations,
        'selected_location': selected_location
    }

    return render(request, 'shops/ration_shops.html', context)
