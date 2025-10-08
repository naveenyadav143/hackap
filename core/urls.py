from django.urls import path, include
from rest_framework import routers
from .views import (
    HouseholdViewSet, AccountEntryViewSet, 
    home, households, account_entries, 
    HouseholdListCreateView, HouseholdUpdateDeleteView
)

router = routers.DefaultRouter()
router.register(r'households', HouseholdViewSet)
router.register(r'entries', AccountEntryViewSet)

urlpatterns = [
    path('', home, name='home'),
    path('households/', households, name='households'),  # template
    path('households/api/', HouseholdListCreateView.as_view(), name='households_api'),
    path('households/<int:id>/', HouseholdUpdateDeleteView.as_view(), name='household_detail'),
    path('account_entries/', account_entries, name='account_entries'),

    path('api/', include(router.urls)),  # DRF API endpoints
    path('i18n/', include('django.conf.urls.i18n')),   # language switch
]
