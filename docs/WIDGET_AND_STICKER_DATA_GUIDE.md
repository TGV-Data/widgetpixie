# Hướng dẫn xử lý Data Widget & Sticker (`widgetpixie`) dành cho AI

Tài liệu này mô tả cấu trúc chuẩn, quy ước định dạng và quy trình kiểm chứng cho dữ liệu **Widget (`widgets/`)** và **Sticker (`stickers/`)** trong repo `TGV-Data/widgetpixie` và app Android (`app/src/main/assets/`).

---

## 1. Quy ước chung
- **Base URL:** `SeverRemoteConfig.DATA_BASE_URL_GITHUB = "https://raw.githubusercontent.com/TGV-Data/widgetpixie/main/"`
- **Đường dẫn trong JSON:** **100% relative path** (`widgets/...`, `stickers/...`). Không hardcode full URL hay commit SHA.
- **Định dạng ảnh:** **100% `.webp`** (`quality = 85`, `method = 4`). Giữ nguyên `.ttf` (font chữ), `.svg` (mask/vector), và `.json` cấu hình. **Cấm** lưu file thiết kế/project (`.aep`, `.psd`, `.mp4`, `.m4v`) trong repo data.

---

## 2. Bản đồ Thư mục ↔ Catalog JSON

### A. Widget (`widgets/`)
| Thư mục | Mục đích | Catalog JSON tương ứng |
|---|---|---|
| `widgets/catalog/` | Asset widget chính (battery, calendar, clock, weather, xpanel, quote, photo) | `data_widget.json`, `data_widget_maxlabs.json`, `data_widget_native_lammatech.json`, `data_widget_photo_lammatech.json`, `data_battery_layers_lammatech.json`, `daily_quote_maxlabs.json` |
| `widgets/photo_effects/` | Hiệu ứng ảnh cho Photo Widget (`.webp` + `.svg` + `effect.json`) | `data_widget_photo_effect.json` |
| `widgets/frames/` | Khung viền widget | `data_frames_widget.json`, `data_frames_widget_lammatech.json` |
| `widgets/fonts/` | Font chữ (`.ttf`) và ảnh preview font (`.webp`) | `data_font.json` |
| `widgets/crop_svg/` | Nền & mask cắt hình SVG (`.webp` + `.svg`) | `data_crop_svg.json` |
| `widgets/samples/` | Ảnh mẫu (`photo_1..20.webp`) | `data_widget.json` |
| `widgets/thumbnails/` | Ảnh xem trước widget | `data_widget.json` |
| `widgets/pepper/` | Tài nguyên silhouette / bundled widget | `BundledWidgetAssets.kt` |

### B. Sticker (`stickers/`)
| Thư mục | Mục đích | Catalog JSON tương ứng |
|---|---|---|
| `stickers/categories/` | 21 icon danh mục sticker (`.webp`) | `data_sticker.json` |
| `stickers/packages/` | 21 gói sticker `package_1..21` (`.webp`) | `data_sticker.json` |

---

## 3. Checklist kiểm chứng (Verification)
- [ ] **0 file `.png` / `.jpg` / `.aep` / `.mp4`** còn sót trong `widgets/` và `stickers/`.
- [ ] **0 full URL** (`https://raw.githubusercontent.com/`) trong các file JSON Widget & Sticker.
- [ ] **0 broken paths:** 100% đường dẫn trong JSON đều tồn tại thực tế trong repo.
