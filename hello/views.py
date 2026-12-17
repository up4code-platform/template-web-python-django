from django.http import HttpResponse


def index(request):
    clicks = int(request.GET.get("clicks", 0))
    return HttpResponse(f"""<!doctype html>
    <body style="margin: 0; height: 100vh; display: grid; place-items: center">
    <a href="?clicks={clicks + 1}" style="font-size: 32px; color: inherit; text-decoration: none">You clicked {clicks} times</a>""")
