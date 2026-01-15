from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.utils.timezone import localdate

from transactions.models import Bill
from .models import (
    RationCard,
    MonthlyRationRecord,
    RationIssueItem
)
from .utils import calculate_entitlement
from shops.models import RationShop, Stock


# =========================
# SHOP OWNER DISTRIBUTION
# =========================
@login_required
def distribute_ration(request):

    if request.user.profile.role != 'shop':
        return HttpResponseForbidden("Access denied")

    try:
        shop = RationShop.objects.get(owner=request.user)
    except RationShop.DoesNotExist:
        return HttpResponseForbidden("No shop assigned to this account")

    # Get stock
    try:
        stock = shop.stock
    except Stock.DoesNotExist:
        return HttpResponseForbidden("Stock not initialized for this shop")

    ration_cards = RationCard.objects.all()
    items = ['rice', 'kerosene']

    if request.method == "POST":

        card_id = request.POST.get("ration_card")
        item = request.POST.get("item")
        quantity_raw = request.POST.get("quantity")

        # -------------------------
        # Quantity validation
        # -------------------------
        try:
            quantity = float(quantity_raw)
        except (TypeError, ValueError):
            return render(request, "distribute_ration.html", {
                "ration_cards": ration_cards,
                "items": items,
                "error": "Invalid quantity entered."
            })

        if quantity <= 0:
            return render(request, "distribute_ration.html", {
                "ration_cards": ration_cards,
                "items": items,
                "error": "Quantity must be greater than zero."
            })

        ration_card = RationCard.objects.get(id=card_id)
        today = localdate()

        # -------------------------
        # ENTITLEMENT
        # -------------------------
        total_entitlement = calculate_entitlement(ration_card, item)

        # -------------------------
        # MONTHLY RECORD (SAFE CREATE)
        # -------------------------
        monthly_record, created = MonthlyRationRecord.objects.get_or_create(
            ration_card=ration_card,
            shop=shop,
            month=today.month,
            year=today.year,
            defaults={
                "entitlement_kg": total_entitlement,
                "collected_kg": 0,
                "remaining_kg": total_entitlement
            }
        )

        # Already collected this month
        issued_so_far = sum(
            i.quantity for i in monthly_record.items.filter(item=item)
        )

        remaining_entitlement = round(total_entitlement - issued_so_far, 2)

        if quantity > remaining_entitlement:
            return render(request, "distribute_ration.html", {
                "ration_cards": ration_cards,
                "items": items,
                "error": f"Only {remaining_entitlement} remaining for {item}."
            })

        # -------------------------
        # STOCK CHECK + REDUCTION
        # -------------------------
        if item == "rice":
            if stock.rice < quantity:
                return render(request, "distribute_ration.html", {
                    "ration_cards": ration_cards,
                    "items": items,
                    "error": "Insufficient rice stock."
                })
            stock.rice -= quantity

        elif item == "kerosene":
            if stock.kerosene < quantity:
                return render(request, "distribute_ration.html", {
                    "ration_cards": ration_cards,
                    "items": items,
                    "error": "Insufficient kerosene stock."
                })
            stock.kerosene -= quantity

        stock.save()  # ✅ STOCK UPDATED

        # -------------------------
        # BILL (ONE PER DAY)
        # -------------------------
        bill, _ = Bill.objects.get_or_create(
            citizen=ration_card.owner,
            shop=shop,
            created_at__date=today
        )

        # -------------------------
        # TRANSACTION LOG
        # -------------------------
        RationIssueItem.objects.create(
            monthly_record=monthly_record,
            bill=bill,
            item=item,
            quantity=quantity
        )

        # -------------------------
        # UPDATE MONTHLY TOTALS
        # -------------------------
        monthly_record.collected_kg += quantity
        monthly_record.remaining_kg -= quantity
        monthly_record.save()

        return redirect("distribute_ration")

    return render(request, "distribute_ration.html", {
        "ration_cards": ration_cards,
        "items": items
    })


# =========================
# CITIZEN RATION HISTORY
# =========================
@login_required
def ration_history(request):

    if request.user.profile.role != 'citizen':
        return HttpResponseForbidden("Access denied")

    try:
        ration_card = RationCard.objects.get(owner=request.user)
    except RationCard.DoesNotExist:
        return render(request, "ration_history.html", {
            "ration_card": None,
            "history": []
        })

    today = localdate()

    records = MonthlyRationRecord.objects.filter(
        ration_card=ration_card,
        month=today.month,
        year=today.year
    )

    history = []

    for record in records:
        item_data = []

        for item in ['rice', 'kerosene']:
            entitlement = calculate_entitlement(ration_card, item)

            transactions = record.items.filter(
                item=item
            ).order_by('issued_at')

            collected = sum(t.quantity for t in transactions)
            remaining = round(entitlement - collected, 2)

            item_data.append({
                "item": item,
                "entitlement": entitlement,
                "collected": collected,
                "remaining": remaining,
                "transactions": transactions
            })

        history.append({
            "shop": record.shop.name,
            "items": item_data
        })

    return render(
        request,
        "ration_history.html",
        {
            "ration_card": ration_card,
            "history": history
        }
    )
