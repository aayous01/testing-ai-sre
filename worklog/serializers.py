from rest_framework import serializers

from worklog.models import WorkItem


class WorkItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = WorkItem
        fields = ["id", "title", "status", "priority", "created_at", "resolved_at"]
        read_only_fields = ["id", "created_at"]
