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
- `index.html`: trang chủ. `style.css`: CSS dùng chung.
- `projects/ecu.html`, `foc.html`, `tools.html`: trang dự án. `projects/<repo>/index.html`: trang giới thiệu repo open-source (9 trang, sinh tay; thêm `.oss` trong style.css).
- `cv.pdf`: CV tải về. `img/`: ảnh (xem `img/README.txt`).

## Bỏ qua khi đọc
`cv.pdf`, `img/`.

## Lệch chuẩn
Chưa theo token UI chung (`standards/ui.md`) đầy đủ; sửa dần khi chỉnh giao diện.
