from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from .models import StudentRecord
from .serializers import StudentRecordSerializer
from .permissions import IsAdminUser, IsAdminOrFaculty, IsOwnerOrAdminOrFaculty


class StudentRecordViewSet(ModelViewSet):
    """
    Part D: Role-Based Authorization per action.

    create / destroy  → Admin only
    update / partial_update → Admin or Faculty
    retrieve / list   → Authenticated (object-level: student sees only own)
    """
    serializer_class = StudentRecordSerializer

    def get_queryset(self):
        user = self.request.user
        # Students only see their own records
        if user.groups.filter(name='Student').exists():
            return StudentRecord.objects.filter(owner=user)
        # Admin and Faculty see all records
        return StudentRecord.objects.all()

    def get_permissions(self):
        if self.action in ['create', 'destroy']:
            permission_classes = [IsAdminUser]
        elif self.action in ['update', 'partial_update']:
            permission_classes = [IsAdminOrFaculty]
        else:
            permission_classes = [IsAuthenticated, IsOwnerOrAdminOrFaculty]
        return [permission() for permission in permission_classes]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
