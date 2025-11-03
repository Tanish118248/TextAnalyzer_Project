from django.http import HttpResponse
from django.shortcuts import render


# def index(request):
#     params = {'name': 'Tanish', 'place': 'India'}
#     return render(request, 'index.html', params)

#     nav = '''
#         <h1>Home</h1>
#         <ul>
#             <li><a href="/">Home</a></li>
#             <li><a href="removepunc">Remove Punctuation</a></li>
#             <li><a href="capitalize">Capitalization</a></li>
#             <li><a href="newline_remove">New Line Remover</a></li>
#             <li><a href="spaceremove">Space Remover</a></li>
#             <li><a href="charcount">Character Counter</a></li>
#         </ul>
#     '''
#     #return HttpResponse(nav) ##not included in templates


def index(request):
    return render(request,'index.html')

def analyze(request):
    djtext = request.GET.get('text','default')
    removepunc = request.GET.get('removepunc','off')
    print(removepunc)
    print(djtext)
    return HttpResponse("remove punc")
