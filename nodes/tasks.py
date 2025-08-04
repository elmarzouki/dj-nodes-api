import time
from celery import shared_task
from .models import Node
from .pathfinding.strategy import BFSStrategy
from .pathfinding.context import PathFinder


@shared_task
def slow_find_path(from_id, to_id):
    time.sleep(5)
    try:
        from_node = Node.objects.get(id=from_id)
        to_node = Node.objects.get(id=to_id)
    except Node.DoesNotExist:
        return {"status": "FAILED", "reason": "Node not found"}
    finder = PathFinder(BFSStrategy())
    path = finder.find_path(from_node, to_node)
    return {"status": "SUCCESS", "path": path}
