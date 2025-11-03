from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
import re
from collections import Counter

WORD_RE = re.compile(r"\\w+", flags=re.UNICODE)
SENTENCE_SPLIT_RE = re.compile(r'[.!?]+')

def compute_stats(text: str, top_n: int = 10):
    if not text:
        return {
            'processed_text': '',
            'word_count': 0,
            'char_count': 0,
            'sentence_count': 0,
            'avg_word_length': 0.0,
            'top_words': []
        }
    processed = text
    chars = len(processed)
    words = WORD_RE.findall(processed.lower())
    word_count = len(words)
    sentences = [s for s in SENTENCE_SPLIT_RE.split(processed) if s.strip()]
    sentence_count = len(sentences)
    avg_word_length = (sum(len(w) for w in words) / word_count) if word_count else 0.0
    counter = Counter(words)
    top_words = [{'word': w, 'count': c} for w, c in counter.most_common(top_n)]
    return {
        'processed_text': processed,
        'word_count': word_count,
        'char_count': chars,
        'sentence_count': sentence_count,
        'avg_word_length': round(avg_word_length,2),
        'top_words': top_words
    }

@method_decorator(csrf_exempt, name='dispatch')
class TextStatsAPIView(APIView):
    """Accepts POST JSON: {"text": "...", "top_n": 10, "remove_punct": true, "to_upper": false, ...}
    Returns JSON with stats and processed_text."""

    def post(self, request, *args, **kwargs):
        try:
            data = request.data
            text = data.get('text', '') or ''
            # options
            if data.get('remove_punct'):
                import string
                text = ''.join(ch for ch in text if ch not in string.punctuation)
            if data.get('to_upper'):
                text = text.upper()
            if data.get('to_lower'):
                text = text.lower()
            if data.get('remove_extra_spaces'):
                text = ' '.join(text.split())
            if data.get('remove_newlines'):
                text = text.replace('\n',' ').replace('\r',' ')

            top_n = int(data.get('top_n', 10))
            stats = compute_stats(text, top_n=top_n)
            return Response(stats)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
