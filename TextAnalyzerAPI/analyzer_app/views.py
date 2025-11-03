from django.http import JsonResponse
from django.shortcuts import render
import string

def analyze_text(request):
    text = request.GET.get('text', '')
    remove_punc = request.GET.get('remove_punc') == 'true'
    upper = request.GET.get('upper') == 'true'
    lower = request.GET.get('lower') == 'true'
    remove_space = request.GET.get('remove_space') == 'true'
    remove_newlines = request.GET.get('remove_newlines') == 'true'

    if remove_punc:
        text = text.translate(str.maketrans('', '', string.punctuation))
    if upper:
        text = text.upper()
    if lower:
        text = text.lower()
    if remove_space:
        text = ' '.join(text.split())
    if remove_newlines:
        text = text.replace('\n', ' ')

    result = {
        'processed_text': text,
        'word_count': len(text.split()),
        'char_count': len(text),
        'sentence_count': text.count('.') + text.count('!') + text.count('?')
    }
    return JsonResponse(result)
