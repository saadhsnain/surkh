<img src="assets/icon.svg" width="52" height="52" alt="">

# Surkh

Surkh is a local, single-user notebook for macOS, in the manner of Notion. It works offline and is written in [Blood](https://blood-lang.org/), drawn by Blood's `ui` library.

![Surkh showing a trip page](docs/screenshot.png)

- **Writing:** formatting shows as you type, never as raw Markdown. `/` adds headings, lists, tasks, quotes, code, pages, links and databases. Select text to format it. Hover beside a block for **+** and the six-dot grip, which moves it or opens its actions. `[[` links to a page.
- **Code blocks:** leave one with Enter on a second empty line, ⌘Enter, or ↓ on its last line.
- **Databases:** each page can hold one, with typed properties and saved table and board views that keep their own filters, sorts, grouping and visible properties.
- **Finding things:** ⌘K searches, ⌘N adds a page, ⌘\\ hides the sidebar. Tasks lists the to-dos of every page. Trash restores pages.
- **Files:** export a page as Markdown or the whole workspace as JSON. Import Markdown or a workspace backup.
- **Menus:** Control-click opens context menus, because Blood's Mac window does not pass on right-clicks.

**[surkh.saadhasnain.com](https://surkh.saadhasnain.com)**

## Download

[Get the latest release](https://github.com/saadhsnain/surkh/releases/latest) for Macs with an Apple chip, macOS 15 or later. macOS blocks it the first time you open it; [the install guide](docs/INSTALL.md) shows how to allow it, with pictures.

## Build

You need Blood 0.0.27 on PATH or in `.blood`, Xcode Command Line Tools and ImageMagick.

```sh
./build-app
open dist/Surkh.app
```

`AGENTS.md` describes the code and how to test it off screen.

## Contribute

A Windows version is coming soon, and development continues. Pull requests are welcome: fork the repository, make your change, run the tests and open a pull request.

## Storage

The workspace is `~/Library/Application Support/Surkh/notebook.json`, saved atomically, with dated backups beside it. There is no sync.

## License

MIT, see `LICENSE`.

## Credits

- Text engine adapted from [Bloodsidian](https://github.com/sakib3201/bloodsidian), MIT, see `LICENSE-bloodsidian`.
- Icons from [Lucide](https://lucide.dev/), see `lib/kit/LICENSE-lucide`.
- Surkh Sans (IBM Plex Sans, set tighter), JetBrains Mono and STIX Two Math, SIL Open Font License, see `assets/fonts`.
