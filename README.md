<!-- header:start -->
<p align="center"><img src=".github/assets/banner-en.png" alt="Video Glow: Soft light around the video, in the colours of the picture" width="100%"></p>

<p align="center">
<a href="https://chromewebstore.google.com/detail/bjgbalkabocifimhnhbcnomeknpbhkea"><img src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/button-video-glow-chrome-en.svg" height="46" alt="Chrome"></a>
<a href="https://addons.mozilla.org/firefox/addon/video-glow/"><img src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/button-video-glow-firefox-en.svg" height="46" alt="Firefox"></a>
<a href="https://vkardin.github.io/video-glow/"><img src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/button-video-glow-site-en.svg" height="46" alt="Website"></a>
</p>

<p align="center">Chrome, Edge, Opera, Firefox · free · MIT<br>
<b>English</b> · <a href="README.ru.md">Русский</a> · <a href="README.uk.md">Українська</a></p>
<!-- header:end -->

Video Glow turns your screen into a small home cinema: a soft light in the colours of the picture appears around any HTML5 video. It works on YouTube, Twitch and any other site, also in fullscreen. Free, no account needed.

<p align="center"><img src="docs/img/glow-en.webp" width="720" alt="Glow around a video"></p>

## Install

- **Chrome, Edge, Brave, Opera:** [Chrome Web Store](https://chromewebstore.google.com/detail/bjgbalkabocifimhnhbcnomeknpbhkea)
- **Firefox:** [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/video-glow/)
- **Manual install:** zip files for Chrome and Firefox on the [Releases](../../releases) page

## Features

- Works on any site, in iframes and in fullscreen (fills the black bars on 16:10 and ultrawide screens)
- Two styles: soft blur or an LED strip, where every spot follows the colour of its edge of the frame
- Room colour: the whole page is tinted in the colours of the video
- Shape, size, edge softness, blur, brightness and saturation are adjustable
- Smooth fade on play and pause, auto-detection of black bars baked into movies
- Picture filters, night comfort, flash protection, glow to the beat of the sound
- Cinema mode, an on/off button on the video, per-site settings, hotkeys, backup
- Six interface themes; English, Deutsch, Español, Polski, Português (Brasil), Türkçe, Русский, Українська

| LED strip | Room colour | Settings |
|---|---|---|
| ![LED strip](docs/img/led-en.webp) | ![Room colour](docs/img/room-en.webp) | ![Settings](docs/img/settings-en.webp) |

## Questions

**Is it like Ambilight on a TV?**<br>
Yes, the same idea without any hardware: the light around the video follows the colours at the edges of the picture. If you do have Philips Hue, WLED or Home Assistant lights, they can follow the video too.

**YouTube already has Ambient mode. Why this?**<br>
Ambient mode works only on YouTube. Video Glow also works on Twitch and other sites with HTML5 video, in fullscreen too, and you choose the shape, size, brightness and style of the light.

**The player is small and the glow looks weak. What can I do?**<br>
Turn on “Room colour”. It tints the whole page around the video, so the size of the player matters much less.

**Does it work on Netflix?**<br>
No. Netflix, Disney+ and similar services protect their video (DRM), and the browser does not let extensions read the picture.

**Will it slow my computer down?**<br>
There is a Lite mode for slower computers. When the video is paused or off screen, the extension uses no CPU.

**Can I use it on a phone?**<br>
Yes, in Firefox for Android. Chrome on phones does not support extensions.

## Repository

| Folder | What is inside |
|---|---|
| [`extension/`](extension) | Extension source (load via `chrome://extensions` → Developer mode → Load unpacked) |
| [`docs/`](docs) | Maintenance notes and README screenshots. The website lives in [vkardin.github.io](https://github.com/vkardin/vkardin.github.io/tree/main/video-glow) |
| [`store/`](store) | Store listing texts, graphics and test scripts |
| [`tools/`](tools) | `build.py` packs the Chrome and Firefox zips |

## Privacy

Video Glow collects no data and sends nothing anywhere: everything runs on your device. [Privacy policy](https://vkardin.github.io/video-glow/privacy.html).

## Feedback and support

- Bugs and ideas: [GitHub Issues](https://github.com/vkardin/video-glow/issues) or [feedback page](https://vkardin.github.io/video-glow/support.html)
- The program is free. If it helps you, you can support it on [Ko-fi](https://ko-fi.com/vkardin), [Donatello](https://donatello.to/vkardin) or [with crypto](https://vkardin.github.io/video-glow/#donate). A star here helps too.

## License

[MIT](LICENSE) © vkardin

<!-- project-family:start -->
## More programs

<p><a href="https://vkardin.github.io/leveler/"><img align="top" width="33.33%" src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/tile-leveler-en.svg" alt="Leveler: You hear the dialogue, explosions don’t blast"></a><a href="https://vkardin.github.io/snapt/"><img align="top" width="33.33%" src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/tile-snapt-en.svg" alt="Snapt: A screenshot in one key, arrows right on top"></a><a href="https://vkardin.github.io/video-drift/"><img align="top" width="33.33%" src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/tile-video-drift-en.svg" alt="Video Drift: Video in a small window above everything else"></a><a href="https://vkardin.github.io/koly/"><img align="top" width="33.33%" src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/tile-koly-en.svg" alt="Коли Є: When the power goes off, and when it is back"></a><a href="https://vkardin.github.io/porih/"><img align="top" width="33.33%" src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/tile-porih-en.svg" alt="Поріг: A courier’s route right to the door, with the intercom code"></a><a href="https://vkardin.github.io/blackoutmode/"><img align="top" width="33.33%" src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/tile-blackoutmode-en.svg" alt="BlackoutMode: Your laptop lasts until the power is back"></a><a href="https://vkardin.github.io/tukk/"><img align="top" width="33.33%" src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/tile-tukk-en.svg" alt="Tukk: Shake the phone, the flashlight is on"></a><a href="https://vkardin.github.io/klokko/"><img align="top" width="33.33%" src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/tile-klokko-en.svg" alt="Klokko: A calm clock while your phone charges"></a><a href="https://vkardin.github.io/uni-homebot/"><img align="top" width="33.33%" src="https://raw.githubusercontent.com/vkardin/vkardin/main/assets/readme/tile-uni-homebot-en.svg" alt="UNI: Your home server answers in Telegram"></a></p>

<p align="center"><a href="https://vkardin.github.io/">All programs</a> · <a href="https://github.com/vkardin">github.com/vkardin</a></p>
<!-- project-family:end -->
