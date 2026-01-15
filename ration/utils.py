from .models import RationRule

def calculate_entitlement(ration_card, item):

    rule = RationRule.objects.filter(
        card_type=ration_card.card_type,
        item=item
    ).first()

    if not rule:
        return 0

    if rule.per_person:
        return rule.quantity * ration_card.family_members

    return rule.quantity
