<p align="center"><img src=".github/assets/banner-ru.png" alt="Video Glow: Мягкий свет вокруг видео в цвет кадра" width="100%"></p>

<h1 align="center">Video Glow</h1>

<p align="center"><b>Подсветка для любого видео в браузере</b><br>
<a href="README.md">English</a> · Русский · <a href="README.uk.md">Українська</a></p>

<p align="center">
<a href="https://chromewebstore.google.com/detail/bjgbalkabocifimhnhbcnomeknpbhkea"><img alt="Chrome Web Store" src="https://img.shields.io/chrome-web-store/v/bjgbalkabocifimhnhbcnomeknpbhkea?label=Chrome&logo=googlechrome&logoColor=white"></a>
<a href="https://addons.mozilla.org/firefox/addon/video-glow/"><img alt="Firefox Add-ons" src="https://img.shields.io/amo/v/video-glow?label=Firefox&logo=firefoxbrowser&logoColor=white"></a>
<a href="https://vkardin.github.io/video-glow/"><img alt="Website" src="https://img.shields.io/badge/site-vkardin.github.io%2Fvideo--glow-222"></a>
<a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-blue"></a>
</p>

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

## Конфиденциальность

Расширение не собирает данные и никуда ничего не отправляет: всё работает на вашем устройстве. [Политика конфиденциальности](https://vkardin.github.io/video-glow/privacy.html).

## Обратная связь и поддержка

- Идеи и ошибки: [страница обратной связи](https://vkardin.github.io/video-glow/support.html) или [GitHub Issues](../../issues/new/choose)
- Поддержать проект криптовалютой: [https://vkardin.github.io/video-glow/#donate](https://vkardin.github.io/video-glow/#donate)

## Что в репозитории

| Папка | Что внутри |
|---|---|
| [`extension/`](extension) | Исходный код расширения (`chrome://extensions` → Режим разработчика → Загрузить распакованное) |
| [`docs/`](docs) | Заметки по поддержке и скриншоты для README. Сайт живёт в [vkardin.github.io](https://github.com/vkardin/vkardin.github.io/tree/main/video-glow) |
| [`store/`](store) | Тексты для магазинов, графика и тестовые скрипты |
| [`tools/`](tools) | `build.py` собирает zip для Chrome и Firefox |


## Лицензия

[MIT](LICENSE) © vkardin

<!-- project-family:start -->

[**vkardin / tools — каталог всех проектов ↗**](https://vkardin.github.io/)
## Другие инструменты от vkardin

| Проект | Описание |
| --- | --- |
| **[Leveler](https://vkardin.github.io/leveler/)** | Ровная громкость, разборчивые диалоги, эквалайзер и управление скоростью. [GitHub](https://github.com/vkardin/leveler) |
| **[Snapt](https://vkardin.github.io/snapt/)** | Скриншоты, стрелки и подписи. Приложение для Windows, macOS и Linux и расширение браузера. [GitHub](https://github.com/vkardin/snapt) |
| **[Video Drift](https://vkardin.github.io/video-drift/)** | Видео поверх других окон, субтитры, сохранение позиции и заметки к моментам. [GitHub](https://github.com/vkardin/video-drift) |
| **[Коли Є](https://vkardin.github.io/koly/ru/)** | Графики отключений света по всем областям Украины: статус сейчас, обратный отсчёт, сегодня и завтра. Виджет для Windows. [GitHub](https://github.com/vkardin/koly) |
| **[BlackoutMode](https://vkardin.github.io/blackoutmode/ru/)** | Ноутбук доживает до конца отключения света: снижает расход, считает, на сколько хватит батареи и павербанка. Windows. [GitHub](https://github.com/vkardin/blackoutmode) |
| **[Tukk](https://vkardin.github.io/tukk/ru/)** | Жесты телефоном для повседневных действий: встряхнуть для фонарика, перевернуть для тишины. Android. [GitHub](https://github.com/vkardin/tukk) |
| **[UNI](https://vkardin.github.io/uni-homebot/)** | Домашний сервер в Telegram: приложения, мониторинг, уведомления и мини-приложение. [GitHub](https://github.com/vkardin/uni-homebot) |

[github.com/vkardin](https://github.com/vkardin) · Независимые инструменты · открытый код
<!-- project-family:end -->
