# Hướng dẫn xử lý Data Wallpaper (`widgetpixie`) dành cho AI

Tài liệu này mô tả cấu trúc chuẩn, quy ước định dạng và quy trình kiểm chứng cho toàn bộ dữ liệu **Wallpaper** trong repo `TGV-Data/widgetpixie` và các catalog JSON trong app Android (`app/src/main/assets/`).

---

## 1. Tổng quan & Quy ước URL

- **Base URL của app:** `SeverRemoteConfig.DATA_BASE_URL_GITHUB = "https://raw.githubusercontent.com/TGV-Data/widgetpixie/main/"`
- **Quy ước đường dẫn trong JSON:** **100% relative path** (ví dụ: `wallpapers/static/aesthetic/aesthetic_1.webp`, `wallpapers/live/...`, `wallpapers/video/...`, `wallpapers/parallax/...`, `wallpapers/svg/...`).
- **Cấm:** Không hardcode full URL `https://raw.githubusercontent.com/...` hoặc commit SHA trong JSON.

---

## 2. Bản đồ Thư mục ↔ Catalog JSON (642 mục Wallpaper)

| Loại | Số mục | Catalog JSON (App) | Thư mục asset (Repo Data) | Định dạng chuẩn |
|---|---:|---|---|---|
| Static Wallpaper (gốc) | 480 | `data_wallpaper.json` | `wallpapers/static/<category>/` | `.webp` |
| Static Wallpaper (LammaTech) | 40 | `data_wallpaper_lammatech.json` | `wallpapers/static/lammatech/` | `.webp` |
| Live & Video Wallpaper | 109 | `data_live_wallpaper.json` | `wallpapers/live/` + `wallpapers/video/` | `.mp4` (video) + `.webp` (thumbnail) |
| Parallax 3D Wallpaper | 7 | `data_pallax.json` | `wallpapers/parallax/` | `.webp` |
| SVG Wallpaper | 6 | `data_wallpaper_svg.json` | `wallpapers/svg/` | `.webp` + `.svg` + `.json` |

---

## 3. Quy chuẩn kỹ thuật BẮT BUỘC khi thêm / sửa Data Wallpaper

1. **Định dạng chuẩn:**
   - Mọi ảnh tĩnh & thumbnail phải là **`.webp`** (`quality = 85`, `method = 4`). Không để sót `.png` / `.jpg`.
   - Video giữ nguyên **`.mp4`** (bản nén mini, tối ưu dung lượng tải).
2. **Độ phân giải:**
   - **Giữ nguyên độ phân giải gốc** cho ảnh hình nền (`static`, `parallax`) để khi cài lên màn hình điện thoại luôn sắc nét, không resize xuống 800px.
3. **Không để file mồ côi (unreferenced):**
   - Mọi file ảnh/video trong `wallpapers/` phải được tham chiếu bởi 1 trong 5 file catalog JSON ở Mục 2.

---

## 4. Checklist kiểm chứng (Verification)

- [ ] **0 file `.png`/`.jpg`** còn sót trong `wallpapers/`.
- [ ] **0 full URL** (`https://raw.githubusercontent.com/`) còn sót trong 5 file JSON Wallpaper.
- [ ] **0 broken paths:** 100% đường dẫn trong 5 file JSON đều tồn tại thực tế trong `wallpapers/`.
