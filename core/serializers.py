from rest_framework import serializers
from .models import User, Household, AccountEntry

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'phone', 'household', 'role']


class HouseholdSerializer(serializers.ModelSerializer):
    class Meta:
        model = Household
        fields = ['id', 'name']

    def validate_name(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError("Household name cannot be empty.")
        return value


class AccountEntrySerializer(serializers.ModelSerializer):
    class Meta:
        model = AccountEntry
        fields = ['id', 'household', 'type', 'category', 'amount', 'date', 'created_by', 'synced']
