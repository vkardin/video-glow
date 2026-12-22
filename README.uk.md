<!-- header:start -->
<p align="center"><img src=".github/assets/banner-uk.png" alt="Video Glow: М’яке світло навколо відео в колір кадру" width="100%"></p>

<p align="center">
<a href="https://chromewebstore.google.com/detail/bjgbalkabocifimhnhbcnomeknpbhkea"><img src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/button-video-glow-chrome-uk.svg" height="46" alt="Chrome"></a>
<a href="https://addons.mozilla.org/firefox/addon/video-glow/"><img src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/button-video-glow-firefox-uk.svg" height="46" alt="Firefox"></a>
<a href="https://vkardin.github.io/video-glow/uk/"><img src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/button-video-glow-site-uk.svg" height="46" alt="Сайт"></a>
</p>

<p align="center">Chrome, Edge, Opera, Firefox · безкоштовно · MIT<br>
<a href="README.md">English</a> · <a href="README.ru.md">Русский</a> · <b>Українська</b></p>
<!-- header:end -->

Video Glow перетворює екран на маленький кінозал: навколо будь-якого HTML5-відео спалахує м’яке світло в колір картинки. Працює на YouTube, Twitch та будь-якому іншому сайті, зокрема в повноекранному режимі. Безкоштовно, без акаунтів.

<p align="center"><img src="docs/img/glow-uk.webp" width="720" alt="Підсвітка навколо відео"></p>

## Встановлення

- **Chrome, Edge, Brave, Opera:** [Chrome Web Store](https://chromewebstore.google.com/detail/bjgbalkabocifimhnhbcnomeknpbhkea)
- **Firefox:** [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/video-glow/)
- **Вручну:** zip-архіви для Chrome і Firefox на сторінці [Releases](../../releases)

## Можливості

- Будь-які сайти, відео в iframe і повноекранний режим (заливає чорні смуги на екранах 16:10 та ультрашироких)
- Два стилі: м’яке розмиття або світлодіодна стрічка, де кожна пляма повторює колір свого краю кадру
- Колір кімнати: уся сторінка м’яко забарвлюється в кольори відео
- Налаштовуються форма, розмір, м’якість краю, розмиття, яскравість і насиченість
- Плавна поява і згасання під час паузи, автовизначення чорних смуг, вшитих у фільм
- Фільтри відео, нічний комфорт, захист від спалахів, сяйво в такт звуку
- Режим кінотеатру, кнопка вкл/викл на відео, власні налаштування для кожного сайту, гарячі клавіші, резервна копія
- Шість тем оформлення; English, Deutsch, Español, Polski, Português (Brasil), Türkçe, Русский, Українська

| Світлодіодна стрічка | Колір кімнати | Налаштування |
|---|---|---|
| ![Стрічка](docs/img/led-uk.webp) | ![Колір кімнати](docs/img/room-uk.webp) | ![Налаштування](docs/img/settings-uk.webp) |

## Запитання

**Це як Ambilight у телевізорі?**<br>
Так, ідея та сама, лише без заліза: світло навколо відео повторює кольори країв кадру. А якщо вдома є лампи Philips Hue, WLED або Home Assistant, вони теж можуть підхоплювати кольори відео.

**На YouTube вже є схожий режим. Навіщо це?**<br>
Режим YouTube працює лише на YouTube. Video Glow працює ще на Twitch та інших сайтах із HTML5-відео, зокрема на весь екран, а форму, розмір, яскравість і стиль світла ви обираєте самі.

**Плеєр маленький, і підсвічування майже не видно. Що робити?**<br>
Увімкніть «Колір кімнати». Він забарвлює всю сторінку навколо відео, і розмір плеєра вже не такий важливий.

**Чи працює на Netflix?**<br>
Ні. Netflix, Disney+ і схожі сервіси захищають відео (DRM), і браузер не дає розширенням читати картинку.

**Комп’ютер не гальмуватиме?**<br>
Для слабких комп’ютерів є легкий режим. На паузі й поза екраном розширення не навантажує процесор.

**Чи можна користуватися на телефоні?**<br>
Так, у Firefox для Android. Chrome на телефонах розширень не підтримує.

## Що в репозиторії

| Тека | Що всередині |
|---|---|
| [`extension/`](extension) | Вихідний код розширення (`chrome://extensions` → Режим розробника → Завантажити розпаковане) |
| [`docs/`](docs) | Нотатки з підтримки та знімки для README. Сайт живе у [vkardin.github.io](https://github.com/vkardin/vkardin.github.io/tree/main/video-glow) |
| [`store/`](store) | Тексти для магазинів, графіка й тестові скрипти |
| [`tools/`](tools) | `build.py` збирає zip для Chrome і Firefox |

## Конфіденційність

Розширення не збирає даних і нікуди нічого не надсилає: усе працює на вашому пристрої. [Політика конфіденційності](https://vkardin.github.io/video-glow/privacy.html).

## Зворотний зв’язок і підтримка

- Помилки та ідеї: [GitHub Issues](https://github.com/vkardin/video-glow/issues) або [сторінка зворотного зв’язку](https://vkardin.github.io/video-glow/uk/support.html)
- Програма безкоштовна. Якщо вона вам допомагає, її можна підтримати на [Ko-fi](https://ko-fi.com/vkardin), [Donatello](https://donatello.to/vkardin) або [криптовалютою](https://vkardin.github.io/video-glow/uk/#donate). Зірка тут теж допомагає.

## Ліцензія

[MIT](LICENSE) © vkardin

<!-- project-family:start -->
## Інші програми

<p><a href="https://vkardin.github.io/leveler/uk/"><img align="top" width="33.33%" src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/tile-leveler-uk.svg" alt="Leveler: Діалоги чути, вибухи не глушать"></a><a href="https://vkardin.github.io/snapt/uk/"><img align="top" width="33.33%" src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/tile-snapt-uk.svg" alt="Snapt: Скриншот однією клавішею, стрілки одразу поверх"></a><a href="https://vkardin.github.io/video-drift/uk/"><img align="top" width="33.33%" src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/tile-video-drift-uk.svg" alt="Video Drift: Відео у віконці поверх усього іншого"></a><a href="https://vkardin.github.io/koly/uk/"><img align="top" width="33.33%" src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/tile-koly-uk.svg" alt="Коли Є: Коли вимкнуть і коли ввімкнуть світло"></a><a href="https://vkardin.github.io/porih/uk/"><img align="top" width="33.33%" src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/tile-porih-uk.svg" alt="Поріг: Маршрут кур’єра до самих дверей, з кодом домофона"></a><a href="https://vkardin.github.io/blackoutmode/uk/"><img align="top" width="33.33%" src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/tile-blackoutmode-uk.svg" alt="BlackoutMode: Ноутбук доживає до кінця відключення"></a><a href="https://vkardin.github.io/tukk/uk/"><img align="top" width="33.33%" src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/tile-tukk-uk.svg" alt="Tukk: Струснув телефон, засвітився ліхтарик"></a><a href="https://vkardin.github.io/klokko/uk/"><img align="top" width="33.33%" src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/tile-klokko-uk.svg" alt="Klokko: Спокійний годинник, поки телефон заряджається"></a><a href="https://vkardin.github.io/uni-homebot/uk/"><img align="top" width="33.33%" src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/tile-uni-homebot-uk.svg" alt="UNI: Домашній сервер відповідає в Telegram"></a></p>

<p align="center"><a href="https://vkardin.github.io/uk/">Усі програми</a> · <a href="https://github.com/vkardin">github.com/vkardin</a></p>
<!-- project-family:end -->
