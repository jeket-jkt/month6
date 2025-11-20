from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Pet
from .serializers import PetSerializer
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404

class PetViewSet(viewsets.ModelViewSet):
    serializer_class = PetSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == "admin":
            return Pet.objects.all()
        return Pet.objects.filter(owner=user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    def update(self, request, *args, **kwargs):
        pet = self.get_object()
        user = request.user
        if pet.owner != user and user.role != "admin":
            return Response({"detail": "Permission denied."}, status=status.HTTP_403_FORBIDDEN)
        return super().update(request, *args, **kwargs)

    def partial_update(self, request, *args, **kwargs):
        pet = self.get_object()
        user = request.user
        if pet.owner != user and user.role != "admin":
            return Response({"detail": "Permission denied."}, status=status.HTTP_403_FORBIDDEN)
        return super().partial_update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        pet = self.get_object()
        user = request.user
        if pet.owner != user and user.role != "admin":
            return Response({"detail": "Permission denied."}, status=status.HTTP_403_FORBIDDEN)
        return super().destroy(request, *args, **kwargs)

    def retrieve(self, request, *args, **kwargs):
        pet = self.get_object()
        user = request.user
        if pet.owner != user and user.role != "admin":
            return Response({"detail": "Permission denied."}, status=status.HTTP_403_FORBIDDEN)
        return super().retrieve(request, *args, **kwargs)