from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from datetime import date
from django.utils import timezone

from ration.models import (
    RationCard,
    MonthlyRationRecord,
    StockArrival
)
from ration.utils import calculate_entitlement


@login_required
def chatbot_response(request):

    user_message = request.GET.get("message", "").lower()
    user = request.user

    response = {
        "text": "Sorry, I didn't understand that.",
        "actions": []
    }

    # =========================
    # INTENT: COMPLAINT
    # =========================
    if "complaint" in user_message:
        response["text"] = "You can submit a complaint against a ration shop."
        response["actions"] = [
            {"label": "Submit Complaint", "url": "/complaint/submit/"}
        ]

    # =========================
    # INTENT: BILL
    # =========================
    elif "bill" in user_message:
        response["text"] = "You can view and download your ration bills."
        response["actions"] = [
            {"label": "My Bills", "url": "/transactions/my-bills/"}
        ]

    # =========================
    # INTENT: REMAINING RATION
    # =========================
    elif any(word in user_message for word in ["remaining", "balance", "left"]):

        try:
            ration_card = RationCard.objects.get(owner=user)
        except RationCard.DoesNotExist:
            response["text"] = "No ration card is linked to your account."
            return JsonResponse(response)

        today = date.today()

        record = MonthlyRationRecord.objects.filter(
            ration_card=ration_card,
            month=today.month,
            year=today.year
        ).first()

        if not record:
            response["text"] = "You have not collected any ration this month yet."
            return JsonResponse(response)

        rice_entitlement = calculate_entitlement(ration_card, "rice")
        rice_collected = sum(
            i.quantity for i in record.items.filter(item="rice")
        )
        rice_remaining = round(rice_entitlement - rice_collected, 2)

        response["text"] = (
            f"This month you are eligible for {rice_entitlement} kg rice.\n"
            f"You have collected {rice_collected} kg.\n"
            f"Remaining balance: {rice_remaining} kg."
        )

    # =========================
    # INTENT: CROWD STATUS
    # =========================
    elif any(word in user_message for word in ["crowd", "busy", "rush"]):

        try:
            ration_card = RationCard.objects.get(owner=user)
        except RationCard.DoesNotExist:
            response["text"] = "No ration card is linked to your account."
            return JsonResponse(response)

        record = MonthlyRationRecord.objects.filter(
            ration_card=ration_card
        ).order_by('-year', '-month').first()

        if not record:
            response["text"] = "Ration shop information not available yet."
            return JsonResponse(response)

        one_hour_ago = timezone.now() - timezone.timedelta(hours=1)

        transaction_count = record.items.filter(
            issued_at__gte=one_hour_ago
        ).count()

        if transaction_count <= 2:
            level = "Low 🟢"
        elif transaction_count <= 6:
            level = "Medium 🟡"
        else:
            level = "High 🔴"

        response["text"] = (
            f"Current crowd status at your ration shop:\n"
            f"{level}\n"
            f"({transaction_count} transactions in the last hour)"
        )

    # =========================
    # INTENT: RATION ARRIVAL ✅ FIXED
    # =========================
    elif any(word in user_message for word in ["arrival", "arrive", "stock", "ration arrive"]):

        try:
            ration_card = RationCard.objects.get(owner=user)
        except RationCard.DoesNotExist:
            response["text"] = "No ration card linked to your account."
            return JsonResponse(response)

        record = MonthlyRationRecord.objects.filter(
            ration_card=ration_card
        ).order_by('-year', '-month').first()

        if not record:
            response["text"] = "Your ration shop is not assigned yet."
            return JsonResponse(response)

        shop = record.shop

        arrivals = StockArrival.objects.filter(
            shop=shop
        ).order_by('-arrival_date')

        if not arrivals.exists():
            response["text"] = (
                f"No stock arrival updates for **{shop.name}** yet.\n"
                f"Usually ration arrives between 5th–10th of the month."
            )
            return JsonResponse(response)

        latest = arrivals.first()

        response["text"] = (
            f"📦 Ration Stock Update\n"
            f"Item: {latest.item.capitalize()}\n"
            f"Arrived on: {latest.arrival_date.strftime('%d %B %Y')}\n"
            f"Shop: {shop.name}"
        )

    # =========================
    # INTENT: HELP
    # =========================
    elif "help" in user_message:
        response["text"] = (
            "I can help you with:\n"
            "- Remaining ration\n"
            "- Crowd status\n"
            "- Ration arrival\n"
            "- Bills\n"
            "- Complaints"
        )

    return JsonResponse(response)
