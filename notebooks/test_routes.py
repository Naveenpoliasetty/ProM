import sys
from speech_to_speec import app

for route in app.routes:
    print(getattr(route, "path", getattr(route, "path_regex", route)))

