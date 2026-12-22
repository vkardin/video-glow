<!-- header:start -->
<p align="center"><img src=".github/assets/banner-ru.png" alt="Video Glow: Мягкий свет вокруг видео в цвет кадра" width="100%"></p>

<p align="center">
<a href="https://chromewebstore.google.com/detail/bjgbalkabocifimhnhbcnomeknpbhkea"><img src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/button-video-glow-chrome-ru.svg" height="46" alt="Chrome"></a>
<a href="https://addons.mozilla.org/firefox/addon/video-glow/"><img src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/button-video-glow-firefox-ru.svg" height="46" alt="Firefox"></a>
<a href="https://vkardin.github.io/video-glow/ru/"><img src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/button-video-glow-site-ru.svg" height="46" alt="Сайт"></a>
</p>

<p align="center">Chrome, Edge, Opera, Firefox · бесплатно · MIT<br>
<a href="README.md">English</a> · <b>Русский</b> · <a href="README.uk.md">Українська</a></p>
<!-- header:end -->

Video Glow превращает экран в маленький кинозал: вокруг любого HTML5-видео загорается мягкий свет в цвет картинки. Работает на YouTube, Twitch, VK Видео и на любом другом сайте, в том числе в полноэкранном режиме. Бесплатно, без аккаунтов.

<p align="center"><img src="docs/img/glow-ru.webp" width="720" alt="Подсветка вокруг видео"></p>

## Установка

- **Chrome, Edge, Brave, Opera:** [Chrome Web Store](https://chromewebstore.google.com/detail/bjgbalkabocifimhnhbcnomeknpbhkea)
- **Firefox:** [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/video-glow/)
- **Вручную:** zip-архивы для Chrome и Firefox на странице [Releases](../../releases)

## Возможности

- Любые сайты, видео в iframe и полноэкранный режим (заливает чёрные полосы на экранах 16:10 и ультрашироких)
- Два стиля: мягкое размытие или светодиодная лента, где каждое пятно повторяет цвет своего края кадра
- Цвет комнаты: вся страница мягко окрашивается в цвета видео
- Настраиваются форма, размер, мягкость края, размытие, яркость и насыщенность
- Плавное появление и затухание при паузе, автоопределение чёрных полос, вшитых в фильм
- Фильтры видео, ночной комфорт, защита от вспышек, свечение в такт звуку
- Режим кинотеатра, кнопка вкл/выкл на видео, свои настройки для каждого сайта, горячие клавиши, резервная копия
- Шесть тем оформления; English, Deutsch, Español, Polski, Português (Brasil), Türkçe, Русский, Українська

| Светодиодная лента | Цвет комнаты | Настройки |
|---|---|---|
| ![Лента](docs/img/led-ru.webp) | ![Цвет комнаты](docs/img/room-ru.webp) | ![Настройки](docs/img/settings-ru.webp) |

## Вопросы

**Это как Ambilight в телевизоре?**<br>
Да, идея та же, только без железа: свет вокруг видео повторяет цвета по краям кадра. А если дома есть лампы Philips Hue, WLED или Home Assistant, они тоже могут подхватывать цвета видео.

**На YouTube уже есть похожий режим. Зачем это?**<br>
Режим YouTube работает только на YouTube. Video Glow работает ещё на Twitch и других сайтах с HTML5-видео, в том числе на весь экран, а форму, размер, яркость и стиль света вы выбираете сами.

**Плеер маленький, и подсветка почти не видна. Что делать?**<br>
Включите «Цвет комнаты». Он окрашивает всю страницу вокруг видео, и размер плеера уже не так важен.

**Работает ли на Netflix?**<br>
Нет. Netflix, Disney+ и похожие сервисы защищают видео (DRM), и браузер не даёт расширениям читать картинку.

**Компьютер не будет тормозить?**<br>
Для слабых компьютеров есть лёгкий режим. На паузе и вне экрана расширение не нагружает процессор.

**Можно ли пользоваться на телефоне?**<br>
Да, в Firefox для Android. Chrome на телефонах расширения не поддерживает.

## Что в репозитории

| Папка | Что внутри |
|---|---|
| [`extension/`](extension) | Исходный код расширения (`chrome://extensions` → Режим разработчика → Загрузить распакованное) |
| [`docs/`](docs) | Заметки по поддержке и скриншоты для README. Сайт живёт в [vkardin.github.io](https://github.com/vkardin/vkardin.github.io/tree/main/video-glow) |
| [`store/`](store) | Тексты для магазинов, графика и тестовые скрипты |
| [`tools/`](tools) | `build.py` собирает zip для Chrome и Firefox |

## Конфиденциальность

Расширение не собирает данные и никуда ничего не отправляет: всё работает на вашем устройстве. [Политика конфиденциальности](https://vkardin.github.io/video-glow/privacy.html).

## Обратная связь и поддержка

- Ошибки и идеи: [GitHub Issues](https://github.com/vkardin/video-glow/issues) или [страница обратной связи](https://vkardin.github.io/video-glow/ru/support.html)
- Программа бесплатная. Если она вам помогает, её можно поддержать на [Ko-fi](https://ko-fi.com/vkardin), [Donatello](https://donatello.to/vkardin) или [криптовалютой](https://vkardin.github.io/video-glow/ru/#donate). Звезда здесь тоже помогает.

## Лицензия

[MIT](LICENSE) © vkardin

<!-- project-family:start -->
## Другие программы

<p><a href="https://vkardin.github.io/leveler/ru/"><img align="top" width="33.33%" src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/tile-leveler-ru.svg" alt="Leveler: Диалоги слышно, взрывы не оглушают"></a><a href="https://vkardin.github.io/snapt/ru/"><img align="top" width="33.33%" src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/tile-snapt-ru.svg" alt="Snapt: Скриншот одной клавишей, стрелки сразу поверх"></a><a href="https://vkardin.github.io/video-drift/ru/"><img align="top" width="33.33%" src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/tile-video-drift-ru.svg" alt="Video Drift: Видео в окошке поверх всего остального"></a><a href="https://vkardin.github.io/koly/ru/"><img align="top" width="33.33%" src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/tile-koly-ru.svg" alt="Коли Є: Когда выключат и когда включат свет"></a><a href="https://vkardin.github.io/porih/ru/"><img align="top" width="33.33%" src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/tile-porih-ru.svg" alt="Поріг: Маршрут курьера до самой двери, с кодом домофона"></a><a href="https://vkardin.github.io/blackoutmode/ru/"><img align="top" width="33.33%" src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/tile-blackoutmode-ru.svg" alt="BlackoutMode: Ноутбук доживает до конца отключения"></a><a href="https://vkardin.github.io/tukk/ru/"><img align="top" width="33.33%" src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/tile-tukk-ru.svg" alt="Tukk: Встряхнул телефон, загорелся фонарик"></a><a href="https://vkardin.github.io/klokko/ru/"><img align="top" width="33.33%" src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/tile-klokko-ru.svg" alt="Klokko: Спокойные часы, пока телефон заряжается"></a><a href="https://vkardin.github.io/uni-homebot/ru/"><img align="top" width="33.33%" src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/tile-uni-homebot-ru.svg" alt="UNI: Домашний сервер отвечает в Telegram"></a></p>

<p align="center"><a href="https://vkardin.github.io/ru/">Все программы</a> · <a href="https://github.com/vkardin">github.com/vkardin</a></p>
<!-- project-family:end -->
