from django.test import TestCase
from rest_framework.test import APIClient

from worklog.models import WorkItem


class WorkItemAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_create_and_list(self):
        response = self.client.post("/api/work-items/", {"title": "Fix login bug", "priority": 3})
        self.assertEqual(response.status_code, 201)

        response = self.client.get("/api/work-items/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)

    def test_stats_with_no_resolved_items(self):
        WorkItem.objects.create(title="Open item", status="open")

        response = self.client.get("/api/work-items/stats/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["count"], 0)
