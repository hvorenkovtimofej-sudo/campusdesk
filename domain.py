"""Domain rules for dormitory service requests."""

CATEGORIES = ('Сантехника', 'Электрика', 'Прочее')
TRANSITIONS = {'Новая': 'В работе', 'В работе': 'Закрыта'}


def validate(room, description, category):
    room, description = room.strip(), description.strip()
    if not room.isdecimal() or not 1 <= int(room) <= 999:
        raise ValueError('Комната: число от 1 до 999')
    if not 10 <= len(description) <= 500:
        raise ValueError('Описание: от 10 до 500 символов')
    if category not in CATEGORIES:
        raise ValueError('Неизвестная категория')
    return int(room), description, category


def next_status(status):
    if status not in TRANSITIONS:
        raise ValueError('Заявка уже закрыта')
    return TRANSITIONS[status]


def by_id(row):
    return row['id']


def by_category(row):
    return row['category'], row['id']


SORT_STRATEGIES = {'id': by_id, 'category': by_category}


def sort_requests(rows, mode='id'):
    return sorted(rows, key=SORT_STRATEGIES.get(mode, by_id))
