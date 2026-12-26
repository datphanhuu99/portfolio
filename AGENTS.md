# AGENTS.md — portfolio

## Mục đích
Website portfolio tĩnh của Phan Huu Dat (Embedded Software Engineer): giới thiệu, CV PDF, trang dự án (ECU, FOC, tools).

## Stack
HTML + CSS thuần, không build, không JS framework.

## Build/test
Không build/test, không có target `_docker/build.sh`. Chạy thử: `python3 -m http.server 8000` trong thư mục repo.

## Test UI/UX
Mở `http://localhost:8000` bằng Playwright/Chromium headless, chụp `index.html` và `projects/*.html` ở khổ desktop + mobile (375px), cả `prefers-color-scheme` sáng/tối. Không có extension.

## Bản đồ
- `index.html`: trang chủ. `site.css`: CSS dùng chung (theme tokens sáng/tối, header, case study).
- `projects/ecu.html`, `foc.html`, `tools.html`: trang dự án. Trang giới thiệu repo open-source nằm ở nhánh `gh-pages` của từng repo (https://datphanhuu99.github.io/<repo>/); portfolio chỉ link tới.
- `repo-pages/`: generator (gen.py, extra.json, style.css, site.js, img/) cho trang giới thiệu 9 repo trên gh-pages; xem `repo-pages/README.md` để sinh lại + push.
- `cv.pdf`: CV tải về. `img/`: ảnh (xem `img/README.txt`).

## Bỏ qua khi đọc
`cv.pdf`, `img/`.

## Lệch chuẩn
Chưa theo token UI chung (`standards/ui.md`) đầy đủ; sửa dần khi chỉnh giao diện.
