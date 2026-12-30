# Surkh

A Notion-style notebook for macOS written only in Blood 0.0.27, drawn by Blood's `ui` library. No web view, TypeScript,
CSS or Swift. The text engine (reader, live editor, diagrams) is adapted from Bloodsidian, MIT, see `LICENSE-bloodsidian`.

## Commands

    export PATH="$PWD/.blood/bin:$PATH"
    blood check app                                    # a few seconds; do this after every edit
    blood build surkh.main --dev -o bin/surkh          # ~10 s
    blood test lib/core lib/kit                        # name packages; run separate packages in parallel
    ./build-app                                        # dist/Surkh.app, optimized and ad-hoc signed
    ./release-app                                      # sign, notarize and publish on GitHub; --dry-run to rehearse
    bin/surkh --sample --page 2 --shot /abs/out.png --theme dark --size 1180x780
    bin/surkh --sample --play "click 60 230; type Hello; key cmd+b; shot /abs/a.png; dump /abs/a.json"

`--play` sends real input through the real window routing, off screen. Use it to prove that a feature works, and LOOK at the
pictures. Commands are listed at the top of `app/play.blood`; points are window points. Blood's Mac window delivers only the
left button, so menus must also open on Control-click (`is_menu_click`). Never open a visible window, capture the screen, or start the app without `--sample` or `--file` on a scratch file:
the user's notebook in `~/Library/Application Support/Surkh/` must never be read or written by an agent or a test.

## Layout

| Path | What |
|---|---|
| `lib/core` | `core.Book`: pages, tree, databases, views, search, Markdown export. Pure; every change to the workspace goes through it. |
| `lib/kit` | Icons, popover menus, fields, pills, buttons, tooltips. Generic over the message type. |
| `lib/theme` | Every colour, size and space. Views never hold a literal colour. `Theme.dark()` and `Theme.light()`. |
| `tools/gallery` | Draws every kit control to a picture: `bin/gallery assets/fonts bin`. |
| `lib/note`, `lib/rich`, `lib/draw` | Markdown to blocks with byte ranges, line layout, diagrams. |
| `app/main.blood`, `args.blood`, `store.blood`, `play.blood` | Window loop; options; the data file and its backups; `--play` and `--shot`. |
| `app/state.blood` | `State`, `Msg`, `update`, `draw` (the window's outer layout). |
| `app/reader.blood`, `paint.blood`, `page.blood`, `type.blood`, `editor/` | The open page's text. |
| `app/api.blood` | What features ask about the text on screen (blocks, cursor, selection) and how they change it. |
| `app/rail*.blood` | Sidebar, palette (⌘K), Home, Tasks, Trash. |
| `app/head*.blood` | Top bar, cover, icon, title, intro, row properties, page menu, import and export. |
| `app/grid*.blood` | The database inside a page: table, board, cells, column and view menus. |
| `app/write*.blood` | Slash menu, formatting bar, block handles and dragging, page links. |

Each feature `x` owns its files and has: a struct (`Rail`, `Head`, `Grid`, `Write`) held in one `State` field, a message enum
wrapped by one `Msg` case, `State.on_x(...)` that handles it, `draw_x(...)`, and `draw_x_over(...)` for its popovers, which `draw`
calls last. `refresh_x` rebuilds what it caches (on `State.touch()`; head, grid and write also on opening a page).
`write_key`, `write_text` and `write_pointer` see input before the text does, and `write_after_edit` runs after it changed.
Open a page with `State.go(id)`; call `State.flush_draft()` before reading bodies from the book. Cover, title, intro and database scroll with the text: they are drawn inside the space that the reader keeps above its
first row, whose height is `head_height(s) + grid_height(s)`.

## Rules

- The Markdown in `Page.body` is the only truth of the text. An edit replaces one byte range in a `Draft`; never rebuild a body
  from blocks. A `Draft` is written back with `Book.set_body`.
- After any change to the book call `s.touch()` (or `s.mark_dirty()` when nothing cached depends on it); the window loop saves atomically after a pause, when the window loses the
  keyboard, and on quitting.
- `draw` runs every frame: no JSON, no cloning of all pages there. Cache what is derived and rebuild it when the book changes.
- Controls come from `lib/kit`, with `let k = kit_look(s.look)`; do not draw your own menus, buttons, icons or fields.
- Paint first, clickable children last: what is painted after a child node does not show. `v.on_input` belongs after its node.
- `v.on_drag` swallows the click of its node: open or select in its `.End` when nothing was dragged. The window's own buttons cover the top left, 80 by 24 points.
- Overlays need `ui.Style { overlay: true }`; a panel that covers the window holds back keys, so name them again inside it.
- Use `blood guide <topic>` (`language`, `ownership`, `effects`, `traps`, `ui`) and `blood show SYMBOL --sig` instead of guessing.
  Params borrow; `mut`/`move` are written at the call; `let` is mutable; `.len()`; `if x is .Some(y)`.
- Comments say why, briefly. No dead code, no TODOs, no placeholder buttons: a control that is visible works.
- User-facing text is short and plain.
