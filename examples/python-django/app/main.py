import os
from wsgiref.simple_server import make_server

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "app.settings")

from django.core.management import call_command  # noqa: E402
from django.core.wsgi import get_wsgi_application  # noqa: E402

from shared.infra.config import load_config  # noqa: E402

application = get_wsgi_application()
call_command("migrate", verbosity=0)
port = load_config().port
print(f"Listening on http://localhost:{port}")
make_server("", port, application).serve_forever()
