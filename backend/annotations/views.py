from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Annotation
from .serializers import AnnotationSerializer


class AnnotationViewSet(viewsets.ModelViewSet):
    serializer_class = AnnotationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Annotation.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def perform_destroy(self, instance):
        # Delete the uploaded image from disk
        if instance.image:
            instance.image.delete(save=False)

        # Delete the database record
        instance.delete()