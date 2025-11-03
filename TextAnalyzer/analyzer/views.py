from django.http import HttpResponse
from django.shortcuts import render
import string

def index(request):
    # Home page template
    return render(request, 'index.html')

def analyze(request):
    # Get text from textarea
    text = request.GET.get('text', '')

    # Check which options are selected
    removepunc = request.GET.get('removepunc', 'off')
    uppercase = request.GET.get('uppercase', 'off')
    lowercase = request.GET.get('lowercase', 'off')
    extraspaceremover = request.GET.get('extraspaceremover', 'off')
    newlineremover = request.GET.get('newlineremover', 'off')

    # Define punctuation characters
    punctuations = string.punctuation

    analyzed = text

    # 🧹 Remove punctuations
    if removepunc == "on":
        analyzed = "".join([char for char in analyzed if char not in punctuations])

    # 🔠 Convert to uppercase
    if uppercase == "on":
        analyzed = analyzed.upper()

    # 🔡 Convert to lowercase
    if lowercase == "on":
        analyzed = analyzed.lower()

    # 🚫 Remove extra spaces
    if extraspaceremover == "on":
        analyzed = " ".join(analyzed.split())

    # ↩️ Remove new lines
    if newlineremover == "on":
        analyzed = analyzed.replace("\n", " ").replace("\r", "")

    # 📊 Text statistics
    word_count = len(analyzed.split())
    char_count = len(analyzed)
    sentence_count = analyzed.count('.') + analyzed.count('!') + analyzed.count('?')

    # Create context dictionary
    params = {
        'purpose': 'Analyzed Text Result',
        'analyzed_text': analyzed,
        'word_count': word_count,
        'char_count': char_count,
        'sentence_count': sentence_count,
    }

    return render(request, 'analyze.html', params)
