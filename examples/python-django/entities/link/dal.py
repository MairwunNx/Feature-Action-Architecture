from django.db.models import F

from .models import Link


class LinkDal:
    """Generic CRUD over links, nothing more."""

    def create(self, code: str, url: str) -> Link:
        return Link.objects.create(code=code, url=url)

    def find_by_code(self, code: str) -> Link | None:
        return Link.objects.filter(code=code).first()

    def add_click(self, code: str) -> None:
        Link.objects.filter(code=code).update(clicks=F("clicks") + 1)
