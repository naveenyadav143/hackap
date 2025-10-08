from rest_framework import viewsets, permissions, serializers
from django.shortcuts import render,redirect
from django.http import JsonResponse
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from .models import Household, AccountEntry, User
from .serializers import AccountEntrySerializer
import json

# ---------------- DRF Serializers ---------------- #

class HouseholdSerializer(serializers.ModelSerializer):
    leader = serializers.SerializerMethodField()

    class Meta:
        model = Household
        fields = ['id', 'name', 'leader']

    def get_leader(self, obj):
        if obj.leader:
            return {'id': obj.leader.id, 'username': obj.leader.username}
        return None

    def validate_name(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError("Household name cannot be empty.")
        return value

# ---------------- DRF ViewSets ---------------- #

class HouseholdViewSet(viewsets.ModelViewSet):
    queryset = Household.objects.all()
    serializer_class = HouseholdSerializer
    permission_classes = [permissions.AllowAny]

    def perform_create(self, serializer):
        user = getattr(self.request, 'user', None)
        serializer.save(leader=user if user and user.is_authenticated else None)


class AccountEntryViewSet(viewsets.ModelViewSet):
    queryset = AccountEntry.objects.all().order_by('-id')
    serializer_class = AccountEntrySerializer
    permission_classes = [permissions.AllowAny]

# ---------------- Template Views ---------------- #

from django.db.models import Sum

def home(request):
    # Total income and expense
    income_total = AccountEntry.objects.filter(type='income').aggregate(total=Sum('amount'))['total'] or 0
    expense_total = AccountEntry.objects.filter(type='expense').aggregate(total=Sum('amount'))['total'] or 0

    # Latest 5 entries
    latest_entries = AccountEntry.objects.all().order_by('-id')[:5]

    return render(request, 'core/home.html', {
        'income_total': income_total,
        'expense_total': expense_total,
        'latest_entries': latest_entries
    })


def households(request):
    return render(request, 'core/households.html')

def account_entries(request):
    households = Household.objects.all()
    entries = AccountEntry.objects.all().order_by('-id')
    return render(request, 'core/account_entries.html', {
        'households': households,
        'entries': entries
    })

# ---------------- API Views ---------------- #

class HouseholdListCreateView(View):
    def get(self, request):
        data = [{'id': h.id, 'name': h.name} for h in Household.objects.all()]
        return JsonResponse(data, safe=False)

    def post(self, request):
        name = request.POST.get('name')
        if not name:
            return JsonResponse({'status': 'error', 'message': 'Name cannot be empty'}, status=400)
        household = Household.objects.create(name=name)
        return JsonResponse({'id': household.id, 'name': household.name}, status=201)


class HouseholdUpdateDeleteView(View):
    def post(self, request, id):
        name = request.POST.get('name')
        if not name:
            return JsonResponse({'status': 'error', 'message': 'Name cannot be empty'}, status=400)
        try:
            household = Household.objects.get(id=id)
            household.name = name
            household.save()
            return JsonResponse({'status': 'success'})
        except Household.DoesNotExist:
            return JsonResponse({'status': 'error', 'message': 'Household not found'}, status=404)

    def delete(self, request, id):
        try:
            household = Household.objects.get(id=id)
            household.delete()
            return JsonResponse({'status': 'success'})
        except Household.DoesNotExist:
            return JsonResponse({'status': 'error', 'message': 'Household not found'}, status=404)


from django.contrib.auth.decorators import login_required

def account_entries(request):
    if request.method == 'POST':
        household_id = request.POST.get('household')
        entry_type = request.POST.get('type')
        category = request.POST.get('category')
        amount = request.POST.get('amount')
        date = request.POST.get('date')

        if household_id and entry_type and category and amount and date:
            AccountEntry.objects.create(
                household_id=household_id,
                type=entry_type,
                category=category,
                amount=amount,
                date=date,
                created_by=request.user if request.user.is_authenticated else None,  # <-- assign None if not logged in
                synced=False
            )
        return redirect('account_entries')

    households = Household.objects.all()
    entries = AccountEntry.objects.all().order_by('-id')
    return render(request, 'core/account_entries.html', {'households': households, 'entries': entries})
