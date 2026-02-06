from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Task


class TaskApiTests(APITestCase):
    def test_create_task_success(self):
        url = reverse("task-list-create")
        payload = {"title": "New task", "status": "active"}

        response = self.client.post(url, payload, format="json")

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Task.objects.count(), 1)
        self.assertEqual(Task.objects.first().title, "New task")

    def test_create_task_invalid_empty_title(self):
        url = reverse("task-list-create")
        payload = {"title": "   ", "status": "active"}

        response = self.client.post(url, payload, format="json")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("title", response.data)

    def test_get_tasks_list(self):
        Task.objects.create(title="Task 1", status="active")
        Task.objects.create(title="Task 2", status="done")

        url = reverse("task-list-create")
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

    def test_get_task_by_id(self):
        task = Task.objects.create(title="One task", status="active")

        url = reverse("task-detail", kwargs={"pk": task.id})
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["id"], task.id)

    def test_patch_task_status(self):
        task = Task.objects.create(title="Patch me", status="active")

        url = reverse("task-detail", kwargs={"pk": task.id})
        response = self.client.patch(url, {"status": "done"}, format="json")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        task.refresh_from_db()
        self.assertEqual(task.status, "done")

    def test_delete_task(self):
        task = Task.objects.create(title="Delete me", status="active")

        url = reverse("task-detail", kwargs={"pk": task.id})
        response = self.client.delete(url)

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Task.objects.filter(id=task.id).exists())
