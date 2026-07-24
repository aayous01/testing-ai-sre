from django.db.models import F, DurationField, ExpressionWrapper
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from worklog.models import WorkItem
from worklog.serializers import WorkItemSerializer


class WorkItemViewSet(viewsets.ModelViewSet):
    queryset = WorkItem.objects.all()
    serializer_class = WorkItemSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        priority = self.request.query_params.get("priority")
        if priority:
            queryset = queryset.filter(priority=int(priority))
        return queryset

    @action(detail=False, methods=["get"])
    def stats(self, request):
        resolved = self.get_queryset().filter(status="resolved")
        durations = resolved.annotate(
            resolution_time=ExpressionWrapper(
                F("resolved_at") - F("created_at"), output_field=DurationField()
            )
        ).values_list("resolution_time", flat=True)

        durations = list(durations)
        if not durations:
            return Response({"count": 0, "avg_resolution_seconds": None})

        avg_seconds = sum(d.total_seconds() for d in durations) / len(durations)
        return Response(
            {"count": len(durations), "avg_resolution_seconds": avg_seconds}
        )

    @action(detail=False, methods=["get"])
    def priority_summary(self, request):
        items = self.get_queryset()
        total_priority = sum(items.values_list("priority", flat=True))
        avg_priority = total_priority / items.count()
        return Response({"count": items.count(), "avg_priority": avg_priority})
