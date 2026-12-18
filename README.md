# samuraiwebsite

Одностраничный лендинг на Bootstrap 5: титульный экран с видеофоном, секция «Story», выпадающее меню и футер.

## Запуск

Статический сайт, сборка не нужна: откройте `index.html` в браузере или поднимите локальный сервер:

```bash
npx serve .
```

## Структура

- `index.html` — страница
- `assets/css`, `assets/js` — стили и скрипты
- `assets/img`, `assets/vd` — изображения и видео
- `assets/vendor` — сторонние библиотеки (Bootstrap, Bootstrap Icons, Boxicons, AOS, GLightbox)

## Политика загрузки ресурсов

Скрипты подключаются из локального каталога assets. Для Google Fonts разрешены таблица стилей и шрифты. При добавлении виджета проверьте CSP в index.html и консоль браузера. Тест разметки — `python -m unittest discover -s tests`.
