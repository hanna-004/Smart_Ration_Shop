from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden

from ration.models import RationIssueItem


@login_required
def transaction_list(request):

    # Only government/admin allowed
    if request.user.profile.role != 'govt':
        return HttpResponseForbidden("Access denied")

    transactions = RationIssueItem.objects.select_related(
        'monthly_record__ration_card',
        'monthly_record__shop'
    ).order_by('-issued_at')

    return render(request, 'transactions/transaction_list.html', {
        'transactions': transactions
    })


from .models import Bill


@login_required
def citizen_bills(request):

    if request.user.profile.role != 'citizen':
        return HttpResponseForbidden("Access denied")

    bills = Bill.objects.filter(
        citizen=request.user
    ).order_by('-created_at')

    return render(
        request,
        "transactions/citizen_bills.html",
        {
            "bills": bills
        }
    )
    
    
from django.shortcuts import get_object_or_404
from django.http import HttpResponseForbidden
from ration.utils import calculate_entitlement


@login_required
def view_bill(request, bill_number):

    bill = get_object_or_404(Bill, bill_number=bill_number)

    # Only the owner citizen or govt can view
    if request.user.profile.role == 'citizen' and bill.citizen != request.user:
        return HttpResponseForbidden("Access denied")

    items_summary = []

    for item in ['rice', 'kerosene']:
        transactions = bill.items.filter(item=item).order_by('issued_at')

        if not transactions.exists():
            continue

        entitlement = calculate_entitlement(
            bill.citizen.rationcard,
            item
        )

        collected = sum(t.quantity for t in transactions)
        remaining = round(entitlement - collected, 2)

        status = "Completed" if remaining <= 0 else "Partial"

        items_summary.append({
            "item": item,
            "transactions": transactions,
            "entitlement": entitlement,
            "collected": collected,
            "remaining": remaining,
            "status": status
        })

    return render(
        request,
        "transactions/view_bill.html",
        {
            "bill": bill,
            "items_summary": items_summary
        }
    )
    