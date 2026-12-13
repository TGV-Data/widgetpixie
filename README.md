# WidgetPixie Data (`TGV-Data/widgetpixie`)

Kho lưu trữ tài nguyên tĩnh (ảnh, icon, wallpaper, widget, control center, sticker) cho ứng dụng Android **WidgetPixie**.
App tải asset qua `https://raw.githubusercontent.com/TGV-Data/widgetpixie/main/<path>`.

## Cấu trúc thư mục theo chức năng

```text
widgetpixie/
├── .github/workflows/          # GitHub Actions (cập nhật weather cache tự động)
├── scripts/                    # Script tiện ích & script xử lý/convert asset
│   ├── publish_weather.py      # Script cập nhật thời tiết
│   └── legacy/                 # Các script convert/rename cũ
├── control_center/             # Chức năng Control Center
│   ├── base/                   # Theme & background tile gốc (theme_*, bg_tile_*.png)
│   ├── toggles/                # Icon trạng thái bật/tắt của Control Center
│   │   ├── on/                 # on_10..on_153
│   │   └── off/                # off_10..off_153
│   ├── maxlabs/                # Bộ Control Center nguồn Maxlabs
│   ├── tomodev/                # Bộ Control Center nguồn Tomodev (tile/icon)
│   └── tomodev_optimized/      # Preview & background Tomodev đã tối ưu WebP
├── themes/                     # Chức năng Theme tổng hợp
│   ├── base/                   # Theme gốc (preview, wallpaper home/lock, icon)
│   ├── lammatech/              # Theme nguồn LammaTech
│   ├── maxlabs/                # Theme nguồn Maxlabs
│   └── widgets/                # Widget đi kèm theo từng Theme
├── icons/                      # Chức năng Icon Pack & Custom Icon
│   ├── base/                   # Bộ icon gốc (icon_1..icon_88) & thumbnail
│   ├── lammatech/              # Icon pack nguồn LammaTech
│   ├── lammatech_custom/       # Background & style cho Custom Icon
│   └── maxlabs/                # Icon pack nguồn Maxlabs
├── wallpapers/                 # Chức năng Wallpaper
│   ├── static/                 # Ảnh nền tĩnh & nguồn LammaTech
│   ├── live/                   # Live wallpaper
│   ├── video/                  # Video wallpaper bản nén (mini)
│   ├── parallax/               # Ảnh nền Parallax
│   └── svg/                    # Ảnh nền SVG
├── widgets/                    # Chức năng Widget & Widget Editor
│   ├── catalog/                # Asset widget (battery, calendar, clock, weather, xpanel, quote, photo)
│   ├── photo_effects/          # Hiệu ứng ảnh cho Photo Widget
│   ├── frames/                 # Khung viền widget
│   ├── fonts/                  # Font chữ (.ttf) & thumbnail
│   ├── crop_svg/               # Background & mask cắt hình SVG
│   ├── samples/                # Ảnh mẫu (photo_1..20)
│   ├── thumbnails/             # Thumbnail xem trước
│   └── pepper/                 # Tài nguyên silhouette / bundled widget
└── stickers/                   # Chức năng Sticker (Wallpaper Editor)
    ├── categories/             # Icon danh mục sticker
    └── packages/               # Các gói sticker (package_1..21)
```

## Quy ước quản lý
- Mọi đường dẫn trong `app/src/main/assets/*.json` của app Android đều trỏ theo cấu trúc trên (nhánh `main`, không hardcode commit SHA).
- Khi thêm asset mới, đặt đúng thư mục chức năng tương ứng và không đặt file/thư mục rời ở root.
