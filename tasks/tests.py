from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
from .models import Task


class AuthTests(APITestCase):
    def test_register_and_login_jwt(self):
        resp = self.client.post(
            "/api/auth/register/",
            {
                "username": "alice",
                "email": "alice@example.com",
                "password": "password123",
            },
            format="json",
        )
        self.assertEqual(resp.status_code, status.HTTP_201_CREATED)

        token_resp = self.client.post(
            "/api/auth/jwt/create/",
            {"username": "alice", "password": "password123"},
            format="json",
        )
        self.assertEqual(token_resp.status_code, status.HTTP_200_OK)
        self.assertIn("access", token_resp.data)


class TaskCrudTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="bob", password="password123")
        token = self.client.post(
            "/api/auth/jwt/create/",
            {"username": "bob", "password": "password123"},
            format="json",
        ).data["access"]
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")

    def test_create_list_retrieve_update_delete_task(self):
        # Create
        create_resp = self.client.post(
            "/api/tasks/",
            {"title": "Test Task", "description": "Do something"},
            format="json",
        )
        self.assertEqual(create_resp.status_code, status.HTTP_201_CREATED)
        task_id = create_resp.data["id"]

        # List
        list_resp = self.client.get("/api/tasks/")
        self.assertEqual(list_resp.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(list_resp.data["count"], 1)

        # Retrieve
        retrieve_resp = self.client.get(f"/api/tasks/{task_id}/")
        self.assertEqual(retrieve_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(retrieve_resp.data["title"], "Test Task")

        # Update
        update_resp = self.client.put(
            f"/api/tasks/{task_id}/",
            {"title": "Updated", "description": "Updated desc", "completed": True},
            format="json",
        )
        self.assertEqual(update_resp.status_code, status.HTTP_200_OK)
        self.assertTrue(update_resp.data["completed"])

        # Delete
        delete_resp = self.client.delete(f"/api/tasks/{task_id}/")
        self.assertEqual(delete_resp.status_code, status.HTTP_204_NO_CONTENT)

    def test_filter_by_completed(self):
        Task.objects.create(owner=self.user, title="t1", completed=True)
        Task.objects.create(owner=self.user, title="t2", completed=False)
        resp = self.client.get("/api/tasks/?completed=true")
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        for item in resp.data["results"]:
            self.assertTrue(item["completed"])


# Create your tests here.
