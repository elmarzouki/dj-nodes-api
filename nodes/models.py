from django.db import models

class Node(models.Model):
    name = models.CharField(max_length=100, unique=True)
    def __str__(self):
        return self.name

class Edge(models.Model):
    from_node = models.ForeignKey(Node, on_delete=models.CASCADE, related_name='from_edges')
    to_node = models.ForeignKey(Node, on_delete=models.CASCADE, related_name='to_edges')

    class Meta:
        unique_together = ('from_node', 'to_node')