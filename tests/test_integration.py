from app import page
from storage import Repository


def test_persistence_and_filter(tmp_path):
    path = tmp_path / 'test.db'
    repo = Repository(path)
    ident = repo.create('12', 'Не работает свет', 'Электрика')
    repo.advance(ident)
    assert Repository(path).list('В работе')[0]['id'] == ident
    repo.advance(ident)
    assert not repo.list('В работе')
    assert repo.list('Закрыта')[0]['id'] == ident


def test_html_escape(tmp_path):
    repo = Repository(tmp_path / 'test.db')
    repo.create('12', '<script>alert(1)</script>', 'Прочее')
    assert '&lt;script&gt;' in page(repo)
    assert '<script>' not in page(repo)
