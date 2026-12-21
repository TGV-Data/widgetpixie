# Hướng dẫn xử lý Data Control Center (`widgetpixie`) dành cho AI

Tài liệu này mô tả cấu trúc chuẩn, quy ước định dạng, 10 nhóm category chuẩn và quy trình kiểm chứng cho toàn bộ dữ liệu **Control Center** trong repo `TGV-Data/widgetpixie` và các catalog JSON trong app Android (`app/src/main/assets/`).

---

## 1. Tổng quan & Quy ước URL

- **Base URL của app:** `SeverRemoteConfig.DATA_BASE_URL_GITHUB = "https://raw.githubusercontent.com/TGV-Data/widgetpixie/main/"`
- **Quy ước đường dẫn trong JSON:** **100% relative path** (ví dụ: `control_center/base/theme_15/background.webp`, `control_center/toggles/on/on_15/on-1.webp`, `control_center/maxlabs/...`, `control_center/tomodev/...`).
- **Cấm:** Không hardcode full URL `https://raw.githubusercontent.com/...` hoặc commit SHA trong JSON.

---

## 2. Bản đồ Thư mục ↔ Catalog JSON (530 bộ Control Center)

| Nguồn | Số bộ | Catalog JSON (App) | Thư mục asset (Repo Data) |
|---|---:|---|---|
| `base` | 144 | `control_center_theme.json` | `control_center/base/` + `control_center/toggles/{on,off}/` |
| `maxlabs` | 127 | `control_center_maxlabs.json` | `control_center/maxlabs/` |
| `tomodev` | 259 | `control_center_tomodev.json` | `control_center/tomodev/` + `control_center/tomodev_optimized/` |

- **Liên kết với Theme:** 95 bộ trong `control_center_theme.json` được tham chiếu từ `data_theme.json` qua trường `idControlCenter`.

---

## 3. Cấu trúc 5 thành phần của 1 bộ Control Center

1. **Ảnh Preview (`thumbnail1`, `thumbnail2`, `thumbnail3`):** Hiển thị trên lưới duyệt Control Center và màn Preview.
2. **Ảnh nền tổng thể (`background`):** Nền phía sau toàn bộ bảng Control Center khi vuốt mở.
3. **Ảnh nền & icon cụm chức năng:** `imgBgConnection`, `imgBgMusic`/`imgMusic`, `imgBgVolume`/`imgVolume`, `imgBgLight`/`imgLight`, `imgFocus`.
4. **Bộ icon bật/tắt (`itemIcons`):** Danh sách ~20–30 nút điều khiển, mỗi nút có 2 ảnh trạng thái **Bật (`on`)** và **Tắt (`off`)**.
5. **Bảng màu UI:** `primaryColor`, `secondaryColor`, `bgColorSelected/Unselected`, `iconColorSelected/Unselected`.
6. **Bố cục nút (`layout`, tuỳ chọn):** Danh sách key theo đúng thứ tự ô trên ảnh preview, app dùng làm layout mặc định khi người dùng chưa tự sửa. Key: `connection`, `music`, `brightness`, `volume`, `rotation`, `focus` (ô dài 2x1: nút Focus, hoặc Timeout ở bộ kiểu iOS), `silent` (ô vuông chuông/Do Not Disturb), key utility (`flashlight`, `clock`, `camera`, `low_power`, `screen_recording`, `voice_recording`, `calculator`, `setting`, `screenshot`, `lock_screen`, `qr_code`, `dark_mode`) và `empty` cho ô preview có nút nhưng data không có art (giữ chỗ trống để các nút khác đúng vị trí). Chỉ ghi key utility khi `itemIcons` có art cho key đó.

---

## 4. Hệ thống 10 Category chuẩn

Toàn bộ 530 bộ chỉ sử dụng đúng **10 mã `category`** sau (không dùng tiền tố tên nguồn như `tomodev_*`):

| Mã (`category`) | Tên hiển thị (EN / VI) | Số lượng hiện tại |
|---|---|---:|
| `festival` | Festival / Lễ hội | 115 |
| `cartoon` | Cartoon / Hoạt hình | 71 |
| `cute` | Cute / Dễ thương | 71 |
| `aesthetic` | Aesthetic / Thẩm mỹ | 70 |
| `dark` | Dark / Tối giản | 50 |
| `pastel` | Pastel / Pastel | 44 |
| `nature` | Nature / Thiên nhiên | 34 |
| `neon` | Neon / Neon | 33 |
| `sport` | Sport / Thể thao | 23 |
| `kpop` | K-Pop / K-Pop | 19 |

---

## 5. Quy chuẩn kỹ thuật BẮT BUỘC khi thêm / sửa Data Control Center

1. **Định dạng ảnh: 100% WebP** (`quality = 85`, `method = 4`). Không để sót `.png`, `.jpg`, `.jpeg`, `.json` thừa trong `control_center/`.
2. **Chuẩn hoá kích thước ảnh preview (`thumbnail1`):** Chiều rộng tối đa **`800px`** (giữ nguyên tỷ lệ gốc, chỉ thu nhỏ ảnh `width > 800px`). Ảnh nền `background` giữ nguyên độ phân giải gốc.
3. **Không để file mồ côi (unreferenced):** Mọi ảnh nằm trong `control_center/` phải được ít nhất 1 trong 3 file catalog JSON tham chiếu.
4. **Quy tắc Category & ID:** Không trùng `id` giữa 3 nguồn; `category` bắt buộc thuộc 1 trong 10 mã chuẩn ở Mục 4.

---

## 6. Checklist kiểm chứng (Verification)

- [ ] **0 file rác/mồ côi:** 100% file trong `control_center/` là `.webp` và đều được tham chiếu trong JSON.
- [ ] **0 full URL:** Không còn chuỗi `https://raw.githubusercontent.com/` trong 3 file JSON.
- [ ] **Kích thước preview:** Không có ảnh `thumbnail1` nào rộng quá `800px`.
- [ ] **Category hợp lệ:** 100% item có `category` nằm trong đúng 10 mã chuẩn.
