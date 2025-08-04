from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from ...models import Node, Edge
from ...serializers import NodeSerializer
from ...tasks import slow_find_path
from celery.result import AsyncResult
from ...pathfinding.strategy import BFSStrategy
from ...pathfinding.context import PathFinder
from django.db import IntegrityError

class CreateNodeAPIView(APIView):
    def post(self, request):
        serializer = NodeSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

class ConnectNodesAPIView(APIView):
    def post(self, request):
        try:
            from_node = Node.objects.get(name=request.data["FromNode"])
            to_node = Node.objects.get(name=request.data["ToNode"])
        except Node.DoesNotExist:
            return Response({"error": "One or both nodes not found."}, status=status.HTTP_404_NOT_FOUND)
        
        Edge.objects.get_or_create(from_node=from_node, to_node=to_node)
        return Response({"status": "connected"})

class FindPathAPIView(APIView):
    def post(self, request):
        try:
            from_node = Node.objects.get(name=request.data["FromNode"])
            to_node = Node.objects.get(name=request.data["ToNode"])
        except Node.DoesNotExist:
            return Response({"error": "One or both nodes not found."}, status=status.HTTP_404_NOT_FOUND)
        
        finder = PathFinder(BFSStrategy())
        path = finder.find_path(from_node, to_node)
        return Response({"path": path})

class SlowFindPathAPIView(APIView):
    def post(self, request):
        try:
            from_node = Node.objects.get(name=request.data["FromNode"])
            to_node = Node.objects.get(name=request.data["ToNode"])
        except Node.DoesNotExist:
            return Response({"error": "One or both nodes not found."}, status=status.HTTP_404_NOT_FOUND)
        
        task = slow_find_path.delay(from_node.id, to_node.id)
        return Response({"task_id": task.id})

class GetSlowPathResultAPIView(APIView):
    def get(self, request):
        task_id = request.query_params.get("task_id")
        result = AsyncResult(task_id)
        if result.ready():
            return Response({"status": "SUCCESS", "path": result.result})
        return Response({"status": result.status})
