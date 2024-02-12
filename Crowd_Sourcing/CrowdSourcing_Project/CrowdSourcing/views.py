from django.http import HttpResponse
from CrowdSourcing.crowdsourcing import CrowdSourcing
from .customization import Customization

def pywebio_application(request):
    try:
        cs = CrowdSourcing()
        custom = Customization(fav='static/favicon.ico', logo='static/Table-Tennis-4.jpeg', wallpaper='static/Table-Tennis-4.jpeg')

        response = custom.run(request)
        cs.main()

        return response

    except Exception as e:
        print(e)
        return HttpResponse("An error occurred")