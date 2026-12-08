from django.urls import path

from app.container import create_container

container = create_container()

urlpatterns = [
    path("links", container.shorten_link),
    path("links/top", container.top_links),
    path("<str:code>", container.open_link),
]
