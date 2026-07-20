from rest_framework import serializers
from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = [
            "id",
            "title",
            "status",
            "priority",
            "due_date",
            "tags",
            "created_at",
        ]
        read_only_fields = [
            "id",
            "created_at",
        ]

    def update(self, instance, validated_data):
        instance.title = validated_data.get("title", instance.title)
        instance.status = validated_data.get("status", instance.status)
        instance.priority = validated_data.get("priority", instance.priority)
        instance.due_date = validated_data.get("due_date", instance.due_date)
        instance.tags = validated_data.get("tags", instance.tags)

        instance.save()

        return instance