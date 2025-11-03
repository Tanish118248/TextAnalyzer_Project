# from django.http import HttpResponse
# def index(request):
#     return HttpResponse("<h1>Tanish is giid</h1> <a href ='https://www.youtube.com/watch?v=AepgWsROO4k&list=PLu0W_9lII9ah7DDtYtflgwMwpT3xmjXY9&index=7'>Django Code With Harry</a> <a> href = 'https://www.youtube.com/watch?v=UrsmFxEIp5k&t=9139s'>Python one shot</a>")


from django.http import HttpResponse
def index(request):
    return HttpResponse('''
        <h1>Welcome to My Django Page</h1>
        <p>Here are some useful links:</p>
        <ul>
            <li><a href="https://www.youtube.com/@CodeWithHarry" target="_blank">Code With Harry (YouTube)</a></li>
            <li><a href="https://www.djangoproject.com/" target="_blank">Official Django Website</a></li>
            <li><a href="https://docs.python.org/3/" target="_blank">Python Documentation</a></li>
        </ul>
    ''')
