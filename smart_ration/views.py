from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login , logout
from django.contrib.auth.decorators import login_required
from accounts.models import Profile
from django.http import HttpResponseForbidden

def home(request):
    return render(request, 'home.html')

def login_view(request):

    # If already logged in, redirect based on role
    if request.user.is_authenticated:
        if hasattr(request.user, 'profile') and request.user.profile.role == 'shop':
            return redirect('shop_dashboard')
        return redirect('citizen_dashboard')

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            # Redirect based on role
            if hasattr(user, 'profile') and user.profile.role == 'shop':
                return redirect('shop_dashboard')
            else:
                return redirect('citizen_dashboard')
        else:
            return render(request, 'login.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('home')

@login_required
def citizen_dashboard(request):
    return render(request, 'citizen_dashboard.html')



@login_required
def shop_dashboard(request):
    if request.user.profile.role != 'shop':
        return HttpResponseForbidden("Access Denied")

    return render(request, 'shop_dashboard.html')


from shops.models import Stock

@login_required
def shops_list(request):
    stocks = Stock.objects.select_related('shop')
    return render(request, 'shops_list.html', {'stocks': stocks})



from shops.models import RationShop, Stock

@login_required
def update_stock(request):
    # Allow only shop owners
    if request.user.profile.role != 'shop':
        return HttpResponseForbidden("Access Denied")

    shop = RationShop.objects.get(owner=request.user)
    stock, created = Stock.objects.get_or_create(shop=shop)

    if request.method == "POST":
        stock.rice = request.POST.get('rice')
        stock.wheat = request.POST.get('wheat')
        stock.sugar = request.POST.get('sugar')
        stock.kerosene = request.POST.get('kerosene')
        stock.crowd_status = request.POST.get('crowd_status')
        stock.save()

    return render(request, 'update_stock.html', {'stock': stock})



from complaints.models import Complaint
from shops.models import RationShop

@login_required
def submit_complaint(request):

    # Only citizens can submit complaints
    if request.user.profile.role != 'citizen':
        return HttpResponseForbidden("Access Denied")

    shops = RationShop.objects.all()

    if request.method == "POST":
        shop_id = request.POST.get('shop')
        description = request.POST.get('description')
        evidence = request.FILES.get('evidence')

        Complaint.objects.create(
            citizen=request.user,
            shop_id=shop_id,
            description=description,
            evidence=evidence
        )

        return redirect('citizen_dashboard')

    return render(request, 'submit_complaint.html', {'shops': shops})



@login_required
def track_complaints(request):

    # Only citizens can track complaints
    if request.user.profile.role != 'citizen':
        return HttpResponseForbidden("Access Denied")

    complaints = Complaint.objects.filter(
        citizen=request.user
    ).order_by('-created_at')

    return render(
        request,
        'complaint_track.html',
        {'complaints': complaints}
    )


@login_required
def shop_complaints(request):

    # Only shop owners allowed
    if request.user.profile.role != 'shop':
        return HttpResponseForbidden("Access Denied")

    shop = RationShop.objects.get(owner=request.user)

    complaints = Complaint.objects.filter(
        shop=shop,
        status='action_taken'
    ).order_by('-created_at')

    return render(
        request,
        'shop_complaints.html',
        {'complaints': complaints}
    )
