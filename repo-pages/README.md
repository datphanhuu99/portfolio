# repo-pages

Generator for the intro pages on the `gh-pages` branch of 8 repos (https://datphanhuu99.github.io/<repo>/).

- `gen.py`: page data (features, hero, install), HTML template. `extra.json`: how-it-works steps, screenshot rows, hero overrides, Releases flag.
- `style.css`, `site.js`: shared by all pages. `img/`: screenshots (real app captures; cyd-tools board, super_files Nemo menu, cast, tag flow, settings are HTML/CSS mockups drawn in gen.py).

## Regenerate
    python3 repo-pages/gen.py /tmp/pages        # needs /tmp/pages/<repo>/ to exist for each repo
Writes `index.html`, `style.css`, `site.js`, `img/` into each `<repo>/`.

## Push
    mkdir -p /tmp/pages && cd /tmp/pages
    for r in tracuuphatnguoi sidetranslate openhaystack-esp32 cyd-tools termux-app super_files ecu-config-platform super_terminal; do
      git clone -q -b gh-pages https://github.com/datphanhuu99/$r.git $r.git   # then gen into $r.git instead, or copy
    done
Simplest: clone each repo's gh-pages into `/tmp/pages/<repo>`, run `gen.py /tmp/pages`, then in each: `git add -A && git commit -m "..." && git push origin gh-pages` (no Co-Authored-By; never touch main).
