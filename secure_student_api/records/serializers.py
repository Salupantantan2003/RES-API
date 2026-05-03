from rest_framework import serializers
from django.contrib.auth.models import User
from .models import StudentRecord

class StudentRecordSerializer(serializers.ModelSerializer):
    owner_username = serializers.ReadOnlyField(source='owner.username')

    class Meta:
        model = StudentRecord
        fields = ['id', 'owner', 'owner_username', 'full_name', 'course', 'year_level', 'created_at', 'updated_at']
        read_only_fields = ['owner', 'created_at', 'updated_at']


class UserRegistrationSerializer(serializers.ModelSerializer):
    """Used by setup script — not exposed as a live endpoint in this lab."""
    password = serializers.CharField(write_only=True)
    role = serializers.ChoiceField(choices=['Admin', 'Faculty', 'Student'], write_only=True)

    class Meta:
        model = User
        fields = ['username', 'password', 'email', 'role']

    def create(self, validated_data):
        from django.contrib.auth.models import Group
        role = validated_data.pop('role')
        user = User.objects.create_user(**validated_data)
        group, _ = Group.objects.get_or_create(name=role)
        user.groups.add(group)
        return user
