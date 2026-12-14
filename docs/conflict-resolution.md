# Фактический локальный конфликт
Две ветки меняли одну строку docs/conflict-demo.txt. После merge первой ветки в main слияние второй вызвало конфликт. Выбрана объединённая формулировка; git add и git commit завершили merge. Удалённые PR не выполнялись.
```
Auto-merging docs/conflict-demo.txt
CONFLICT (content): Merge conflict in docs/conflict-demo.txt
Automatic merge failed; fix conflicts and then commit the result.
*   dfff687 Разрешить конфликт статуса
|\  
| * e83de97 Уточнить статус демонстрации
* |   21719f6 Объединить изменения A
|\ \  
| |/  
|/|   
| * 55fd161 Уточнить статус проверки
|/  
* 76c0ef9 Создать учебный проект и документацию
```
