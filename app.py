"""Local extractive question answering for study notes."""
import math
import re
from collections import Counter
from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs

STOP = set("a an the what which why how when where who is are does do can did it of in on to for by and with from my explain me tell about".split())

def tokens(text):
    return set(re.findall(r"\w+(?:\+\+|#)?", text.casefold())) - STOP

def search(notes, question):
    lines = [(i, s.strip()) for i, s in enumerate(notes.splitlines(), 1) if s.strip()]
    docs = [tokens(s) for _, s in lines]
    counts = Counter(word for doc in docs for word in doc)
    # Rare terms carry more information. Each word counts once per line.
    weights = {w: 1 + math.log((1 + len(lines))/(1 + n)) for w, n in counts.items()}
    query = tokens(question)
    results = []
    for (number, sentence), doc in zip(lines, docs):
        shared = doc & query
        if not shared:
            continue
        # Cosine ranking. Query length is constant across all lines.
        score = sum(weights[w]**2 for w in shared) / math.sqrt(sum(weights[w]**2 for w in doc))
        results.append((score, number, sentence, sorted(shared)))
    return sorted(results, key=lambda row: -row[0])[:3]

def page(notes, question, submitted=False):
    output = ''
    if submitted:
        rows = search(notes, question)
        output = '<h2>Closest passages</h2>'
        if not rows:
            output += '<p>No matching keywords. Try another term from your notes.</p>'
        for _, number, sentence, words in rows:
            output += f'<article><small>LINE {number} · {escape(", ".join(words))}</small><p>{escape(sentence)}</p></article>'
    template = Path(__file__).with_name('index.html').read_text(encoding='utf8')
    values = dict(notes=escape(notes), question=escape(question), results=output)
    return re.sub(r'@(notes|question|results)@', lambda m: values[m[1]], template)

class Handler(BaseHTTPRequestHandler):
    def show(self, html):
        data = html.encode()
        self.send_response(200)
        self.send_header('Content-Type','text/html; charset=utf-8')
        self.send_header('Content-Length',str(len(data)))
        self.send_header('Cache-Control','no-store')
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        notes = Path(__file__).with_name('sample.txt').read_text(encoding='utf8')
        self.show(page(notes, 'Which structure uses FIFO?'))

    def do_POST(self):
        size = int(self.headers.get('Content-Length', 0))
        if not 0 < size <= 500000:
            return self.send_error(413)
        fields = parse_qs(self.rfile.read(size).decode(errors='replace'))
        self.show(page(fields.get('notes',[''])[0], fields.get('question',[''])[0], True))

if __name__ == '__main__':
    server = HTTPServer(('127.0.0.1', 8765), Handler)
    print('Open http://127.0.0.1:8765 in your browser. Press Ctrl+C to stop.')
    server.serve_forever()
