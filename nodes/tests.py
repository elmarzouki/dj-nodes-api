from django.test import TestCase
from .models import Node, Edge
from rest_framework.test import APIClient
from unittest.mock import patch

class GraphTests(TestCase):
    def setUp(self):
        self.a = Node.objects.create(name="A")
        self.b = Node.objects.create(name="B")
        self.c = Node.objects.create(name="C")
        Edge.objects.create(from_node=self.a, to_node=self.b)
        Edge.objects.create(from_node=self.b, to_node=self.c)
        self.client = APIClient()

    def test_create_node(self):
        response = self.client.post(
            "/api/v1/nodes/",
            data={"name": "D"},
            content_type="application/json"
        )
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()["name"], "D")

    def test_create_duplicate_node(self):
        response = self.client.post(
            "/api/v1/nodes/",
            data={"name": "A"},  # Already exists
            content_type="application/json"
        )
        self.assertEqual(response.status_code, 400)

    def test_connect_nodes(self):
        self.client.post("/api/v1/nodes/", data={"name": "X"}, content_type="application/json")
        self.client.post("/api/v1/nodes/", data={"name": "Y"}, content_type="application/json")

        response = self.client.post(
            "/api/v1/connect/",
            data={"FromNode": "X", "ToNode": "Y"},
            content_type="application/json"
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "connected")


    def test_connect_nodes_missing(self):
        response = self.client.post(
            "/api/v1/connect/",
            data={"FromNode": "X", "ToNode": "Y"},
            content_type="application/json"
        )
        self.assertEqual(response.status_code, 404)

    def test_find_path(self):
        response = self.client.post(
            "/api/v1/find-path/",
            data={"FromNode": "A", "ToNode": "C"},
            content_type="application/json"
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["path"], ["A", "B", "C"])

    def test_find_path_missing_node(self):
        response = self.client.post(
            "/api/v1/find-path/",
            data={"FromNode": "A", "ToNode": "Z"},
            content_type="application/json"
        )
        self.assertEqual(response.status_code, 404)

    def test_slow_find_path_and_result(self):
        with patch("nodes.tasks.slow_find_path.delay") as mocked_delay:
            mocked_delay.return_value.id = "mocked-task-id"
            response = self.client.post(
                "/api/v1/slow-find-path/",
                data={"FromNode": "A", "ToNode": "C"},
                content_type="application/json"
            )
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.json()["task_id"], "mocked-task-id")

    def test_slow_find_path_with_invalid_node(self):
        response = self.client.post(
            "/api/v1/slow-find-path/",
            data={"FromNode": "A", "ToNode": "Z"},  # Z doesn't exist
            content_type="application/json"
        )
        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json()["error"], "One or both nodes not found.")

    def test_get_slow_path_result_pending(self):
        with patch("nodes.api.v1.views.AsyncResult") as mock_result:
            mock_result.return_value.ready.return_value = False
            mock_result.return_value.status = "PENDING"
            response = self.client.get("/api/v1/get-slow-path/?task_id=mocked-id")
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.json()["status"], "PENDING")

    def test_get_slow_path_result_success(self):
        with patch("nodes.api.v1.views.AsyncResult") as mock_result:
            mock_result.return_value.ready.return_value = True
            mock_result.return_value.result = ["A", "C"]
            response = self.client.get("/api/v1/get-slow-path/?task_id=mocked-id")
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.json()["status"], "SUCCESS")
            self.assertEqual(response.json()["path"], ["A", "C"])
