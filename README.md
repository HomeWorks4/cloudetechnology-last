# cloudetechnology-last
# Запуск

python app.py
Сервер работает на http://127.0.0.1:8001. Остановить — Ctrl+C.

Сначала создайте материалы и запишите ID из ответа:

curl -i -X POST -H "Content-Type: application/json" \
  -d '{"title":"Материал по Python","topic":"python"}' \
  http://127.0.0.1:8001/api/items

В update_item.json:

{"title":"Обновлённый материал","topic":"linux"}

Корректный PUT, замените [ID] на ID записи:

curl -i -X PUT -H "Content-Type: application/json" \
  --data-binary @update_item.json \
  http://127.0.0.1:8001/api/items/[ID]
  
Проверьте фильтр после обновления темы:
curl -i "http://127.0.0.1:8001/api/items?topic=python"
curl -i "http://127.0.0.1:8001/api/items?topic=linux"
