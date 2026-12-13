# Hướng dẫn xử lý Data Theme (`widgetpixie`) dành cho AI

Tài liệu này mô tả cấu trúc chuẩn, quy ước định dạng và quy trình kiểm chứng cho toàn bộ dữ liệu **Theme** trong repo `TGV-Data/widgetpixie` và các catalog JSON tương ứng trong app Android (`app/src/main/assets/`).

---

## 1. Tổng quan & Quy ước URL

- **Base URL của app:** `SeverRemoteConfig.DATA_BASE_URL_GITHUB = "https://raw.githubusercontent.com/TGV-Data/widgetpixie/main/"`
- **Quy ước đường dẫn trong JSON:** Toàn bộ đường dẫn trong 6 file JSON Theme **BẮT BUỘC dùng relative path** (ví dụ: `themes/base/theme_home_1.webp`, `themes/lammatech/theme57/banner.webp`, `themes/maxlabs/aesthetic/.../preview.webp`).
- **Cấm:** Không hardcode full URL `https://raw.githubusercontent.com/...` hoặc commit SHA trong JSON.

---

## 2. Bản đồ Thư mục ↔ Catalog JSON (760 bộ Theme)

| Nguồn | Dải ID | Catalog Theme (App) | Catalog Widget đi kèm (App) | Thư mục asset (Repo Data) |
|---|---|---|---|---|
| `base` (98 bộ) | `1..98` | `data_theme.json` | `data_theme_widget.json` | `themes/base/` *(19 bộ dùng icon ở `icons/base/`)* |
| `lammatech` (276 bộ) | `61xxx` | `data_theme_lammatech.json` | `data_theme_widgets_available_lammatech.json` | `themes/lammatech/theme<id>/` |
| `maxlabs` (386 bộ) | `30xxx` | `data_theme_maxlabs.json` | `data_theme_widget_maxlabs.json` | `themes/maxlabs/<category>/<slug>/` + `themes/widgets/maxlabs/` |

---

## 3. Cấu trúc 5 thành phần của 1 bộ Theme

Mỗi bộ theme được liên kết xuyên suốt theo `id`:

1. **Ảnh Preview tổng thể (`themeHome`):**
   - Dùng cho lưới duyệt Theme, Carousel, màn Preview chi tiết (`ThemePreviewFragment`), và thumbnail tóm tắt.
   - **Quy tắc cứng:** `themeHome` chỉ dùng để hiển thị mockup UI, **không bao giờ** được cài làm hình nền thật cho điện thoại.
   - Luôn đi kèm `themeHomeWidth` và `themeHomeHeight` khớp chính xác với kích thước ảnh thật.
2. **Hình nền thật (`home` & `themeLock`):**
   - Chỉ tải khi user bấm **Download / Apply** theme.
   - `base` và `lammatech` có 2 file riêng cho Home & Lock; `maxlabs` dùng chung 1 file `wallpaper.webp`.
3. **Bộ Icon ứng dụng (`icon` / `iconAssets`):**
   - `base` & `maxlabs`: lưu prefix đường dẫn trong `icon` + `countIcon` + mảng `iconIndices` (app ghép `${icon}_${index}.webp`).
   - `lammatech`: lưu mảng `iconAssets` gồm các object `{ "sourceSlot": Int, "url": String }`.
4. **Bộ Widget đi kèm (`data_theme_widget*.json`):**
   - Khớp theo `id` của Theme.
   - Mỗi item trong `data[]` dùng chung 1 schema: `{ "id", "type", "span", "thumbnail", "prefs" }`.
   - `span`: `1` = Small, `2` = Medium, `3` = Large.
5. **Control Center đi kèm (`idControlCenter` — tuỳ chọn):**
   - Chỉ có ở nguồn `base` (95/98 bộ), trỏ tới `id` hợp lệ trong `control_center_theme.json`.

---

## 4. Quy chuẩn kỹ thuật BẮT BUỘC khi thêm / sửa / tối ưu Data Theme

Khi AI thêm theme mới hoặc xử lý lại data Theme, phải tuân thủ toàn bộ các quy tắc sau:

1. **Định dạng ảnh: 100% WebP**
   - Mọi ảnh (`themeHome`, `home`, `themeLock`, `icon`, `widget`) phải ở định dạng **`.webp`** (khuyến nghị `quality = 85`, `method = 4`).
   - Không để sót `.png`, `.jpg`, `.txt`, `.aep` hay file nháp trong `themes/`.
2. **Chuẩn hoá kích thước ảnh:**
   - **`themeHome` (preview):** Chiều rộng tối đa **`800px`** (giữ nguyên tỷ lệ gốc, chỉ thu nhỏ ảnh `width > 800px` bằng `LANCZOS`, không phóng to ảnh nhỏ hơn). Sau khi resize **phải cập nhật lại** `themeHomeWidth` và `themeHomeHeight` trong JSON.
   - **`home` & `themeLock` (hình nền thật):** Giữ nguyên độ phân giải gốc (không resize xuống 800px) để đảm bảo sắc nét khi cài lên màn hình điện thoại.
   - **Icon ứng dụng:** Ảnh vuông tỷ lệ **1:1** (`128×128` hoặc `150×150`).
3. **Quy tắc ID & Trùng lặp:**
   - Không tạo trùng `id` giữa 3 nguồn (`base`, `lammatech`, `maxlabs`).
   - Khi thêm bộ theme mới, đảm bảo có đủ bản ghi tương ứng ở cả `data_theme*.json` và `data_theme_widget*.json`.
   - Nếu gán `idControlCenter`, phải kiểm tra `id` đó tồn tại trong `control_center_theme.json`.
4. **Lưu ý đồng bộ code Android (khi cập nhật app):**
   - Vì toàn bộ icon trong `themes/` và `icons/` đã chuyển sang **`.webp`**, mọi chỗ ghép đuôi ảnh động trong code Android (như `ThemeIconAppMapping.kt`, `ThemeSelectViewModel.kt`, `SelectIconFragment.kt`) cần ghép đuôi `.webp` thay vì `.png`.

---

## 5. Checklist kiểm chứng sau khi xử lý (Verification)

Trước khi hoàn tất bất kỳ thay đổi nào trên data Theme, AI cần chạy kiểm tra tự động:
- [ ] **0 file rác:** Không có `.png`, `.jpg`, `.txt` trong `themes/` (ngoại trừ 1 file `.svg` hợp lệ nếu được tham chiếu).
- [ ] **0 broken paths:** Mọi đường dẫn trong 6 file `data_theme*.json` và `data_theme_widget*.json` đều tồn tại thực tế trong repo `widgetpixie`.
- [ ] **0 full URL:** Không còn chuỗi `https://raw.githubusercontent.com/` trong 6 file JSON Theme.
- [ ] **Khớp kích thước:** `themeHomeWidth` và `themeHomeHeight` trong JSON khớp 100% với kích thước thật của file ảnh `themeHome`, và không có ảnh `themeHome` nào rộng quá `800px`.
- [ ] **Khớp ID:** 100% `id` trong `data_theme*.json` có bản ghi tương ứng trong `data_theme_widget*.json`, và 100% `idControlCenter` (nếu có) tồn tại trong `control_center_theme.json`.
