import pytest
from domain import validate, next_status, sort_requests


@pytest.mark.parametrize('room', ['1', '999'])
def test_valid_room(room):
    assert validate(room, 'x'*10, 'Прочее')[0] == int(room)


@pytest.mark.parametrize('room', ['0', '1000', 'abc'])
def test_invalid_room(room):
    with pytest.raises(ValueError):
        validate(room, 'x'*10, 'Прочее')


@pytest.mark.parametrize('length', [9, 501])
def test_invalid_length(length):
    with pytest.raises(ValueError):
        validate('1', 'x'*length, 'Прочее')


def test_max_length():
    assert len(validate('1', 'x'*500, 'Прочее')[1]) == 500


def test_invalid_category():
    with pytest.raises(ValueError):
        validate('1', 'x'*10, 'Other')


def test_transition():
    assert next_status('Новая') == 'В работе'
    assert next_status('В работе') == 'Закрыта'
    with pytest.raises(ValueError):
        next_status('Закрыта')


def test_strategy():
    rows = [{'id': 2, 'category': 'А'}, {'id': 1, 'category': 'Б'}]
    assert sort_requests(rows)[0]['id'] == 1
    assert sort_requests(rows, 'category')[0]['id'] == 2
