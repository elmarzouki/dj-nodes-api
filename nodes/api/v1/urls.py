from django.urls import path
from . import views

urlpatterns = [
    path("nodes/", views.CreateNodeAPIView.as_view(), name="create_node"),
    path("connect/", views.ConnectNodesAPIView.as_view(), name="connect_nodes"),
    path("find-path/", views.FindPathAPIView.as_view(), name="find_path"),
    path("slow-find-path/", views.SlowFindPathAPIView.as_view(), name="slow_find_path"),
    path("get-slow-path/", views.GetSlowPathResultAPIView.as_view(), name="get_slow_path"),
]
