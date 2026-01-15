from django.urls import path
from .views import transaction_list, citizen_bills, view_bill

urlpatterns = [
    path('', transaction_list, name='transaction_list'),           # govt
    path('my-bills/', citizen_bills, name='citizen_bills'),        # citizen
    path('bill/<uuid:bill_number>/', view_bill, name='view_bill'), # view bill
]
