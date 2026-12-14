# ЛР 9. CI/CD
Workflow: pull_request → ruff + pytest; push main/tag → проверки → docker build → artifact. GitHub Settings → Rules → ruleset main: require pull request, 1 approval, required check checks; запрет обхода. Удалённая настройка не выполнена.
Локально: `docker build -t campusdesk:v1.0.0 .` затем `docker run --rm -p 127.0.0.1:8000:8000 -v campusdesk-data:/data campusdesk:v1.0.0`. Docker недоступен в среде подготовки; сборка не проверена.
