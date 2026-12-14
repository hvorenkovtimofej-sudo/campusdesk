"""Local web interface; no external runtime dependencies."""
import os
from html import escape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

from domain import CATEGORIES, sort_requests
from storage import Repository


def page(repo, status='', mode='id', error=''):
    options = ''.join(f'<option>{escape(c)}</option>' for c in CATEGORIES)
    rows = []
    for r in sort_requests(repo.list(status), mode):
        action = '' if r['status'] == 'Закрыта' else (
            f'<form method="post" action="/advance"><button name="id" '
            f'value="{r["id"]}">Следующий статус</button></form>')
        cells = ''.join(f'<td>{escape(str(r[k]))}</td>' for k in
                        ('id', 'room', 'description', 'category', 'status'))
        rows.append(f'<tr>{cells}<td>{action}</td></tr>')
    return f'''<!doctype html><html lang="ru"><meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>CampusDesk</title><style>
    body{{font:16px system-ui;max-width:1000px;margin:32px auto;padding:16px;
    background:#f4f6fa;color:#17233a}} section{{background:white;padding:20px;
    border-radius:12px;margin:16px 0}} input,select,textarea,button{{padding:8px;
    margin:5px;border:1px solid #aab4c4;border-radius:6px}} button{{background:
    #2458a6;color:white}} table{{width:100%;border-collapse:collapse}}
    td,th{{padding:9px;border-bottom:1px solid #ddd;text-align:left}}
    </style><h1>CampusDesk — заявки общежития</h1><section><h2>Новая заявка</h2>
    <p role="alert">{escape(error)}</p><form method="post" action="/create">
    <label>Комната <input name="room" required type="number" min="1" max="999"></label>
    <label>Категория <select name="category">{options}</select></label><br>
    <label>Описание <textarea name="description" required minlength="10"
    maxlength="500"></textarea></label><button>Отправить</button></form></section>
    <section><h2>Журнал заявок</h2><form method="get"><label>Статус
    <select name="status"><option value="">Все</option>{''.join(
        f'<option {"selected" if status == s else ""}>{s}</option>' for s in
        ('Новая', 'В работе', 'Закрыта'))}</select></label><label>Сортировка
    <select name="sort"><option value="id">Номер</option><option value="category"
    {'selected' if mode == 'category' else ''}>Категория</option></select></label>
    <button>Показать</button></form><p>Найдено: {len(rows)}</p><table><tr>
    <th>№</th><th>Комната</th><th>Описание</th><th>Категория</th><th>Статус</th>
    <th>Действие</th></tr>{''.join(rows)}</table></section></html>'''


def handler(repo):
    class Handler(BaseHTTPRequestHandler):
        def respond(self, content, status=200):
            self.send_response(status)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(content.encode())

        def do_GET(self):
            url = urlsplit(self.path)
            if url.path != '/':
                self.respond('Не найдено', 404)
                return
            q = parse_qs(url.query)
            self.respond(page(repo, q.get('status', [''])[0], q.get('sort', ['id'])[0]))

        def do_POST(self):
            try:
                size = int(self.headers.get('Content-Length', 0))
                if not 0 <= size <= 8192:
                    raise ValueError('Слишком большой запрос')
                data = parse_qs(self.rfile.read(size).decode())
                if self.path == '/create':
                    repo.create(*(data.get(k, [''])[0] for k in
                                  ('room', 'description', 'category')))
                elif self.path == '/advance':
                    repo.advance(int(data.get('id', ['0'])[0]))
                else:
                    self.respond('Не найдено', 404)
                    return
            except (ValueError, UnicodeError) as exc:
                self.respond(page(repo, error=str(exc)), 400)
                return
            self.send_response(303)
            self.send_header('Location', '/')
            self.end_headers()
    return Handler


if __name__ == '__main__':
    repository = Repository(os.getenv('DB_PATH', 'requests.sqlite3'))
    host = os.getenv('HOST', '127.0.0.1')
    print('CampusDesk: http://localhost:8000', flush=True)
    ThreadingHTTPServer((host, 8000), handler(repository)).serve_forever()
