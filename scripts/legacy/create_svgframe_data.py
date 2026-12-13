import os
import json
import re
from xml.etree import ElementTree as ET

# Đường dẫn thư mục
svg_path = r"c:\diy_widget_data\Template_V1\svg_wallpaper"

# Lấy danh sách file
svg_files = sorted([f for f in os.listdir(svg_path) if f.startswith("wallpaper_svg_") and f.endswith(".svg")])
bg_files = sorted([f for f in os.listdir(svg_path) if f.startswith("wallpaper_background_") and f.endswith(".png")])

if not svg_files or not bg_files:
    print("❌ Không tìm thấy file SVG hoặc background!")
    exit(1)

print(f"✅ Tìm thấy {len(svg_files)} file SVG và {len(bg_files)} file background")

# Màu placeholder mặc định (có thể mở rộng)
placeholder_colors = ["#EEEDFE", "#E1F5EE", "#FAECE7", "#FFF3E0", "#F3E5F5"]

# Tạo JSON cho mỗi wallpaper
for idx, svg_file in enumerate(svg_files):
    svg_num = idx + 1
    svg_full_path = os.path.join(svg_path, svg_file)
    
    # Parse SVG để lấy viewBox
    tree = ET.parse(svg_full_path)
    root = tree.getroot()
    
    viewbox = root.get('viewBox', '0 0 1080 2340')
    viewbox_parts = viewbox.split()
    viewBox_width = int(viewbox_parts[2])
    viewBox_height = int(viewbox_parts[3])
    
    # Lấy tất cả path từ SVG
    slots = []
    slot_id = 1
    
    # Tìm namespace
    ns = {'svg': 'http://www.w3.org/2000/svg'}
    paths = root.findall('.//svg:path', ns)
    
    if not paths:
        paths = root.findall('.//path')  # Nếu không có namespace
    
    for path_elem in paths:
        path_data = path_elem.get('d', '')
        if path_data:
            color = placeholder_colors[(slot_id - 1) % len(placeholder_colors)]
            slots.append({
                "id": slot_id,
                "pathData": path_data,
                "placeholderColorHex": color
            })
            slot_id += 1
    
    # Tìm file background tương ứng
    bg_file = f"wallpaper_background_{svg_num}.png"
    if bg_file not in bg_files:
        bg_file = bg_files[0]  # Dùng background đầu tiên nếu không tìm thấy
    sticker_file = f"sticker_background_{svg_num}.png"
    if sticker_file not in bg_files:
        sticker_file = bg_files[0]  # Dùng background đầu tiên nếu không tìm thấy

    # Tạo object JSON
       # Tạo object JSON
    wallpaper_data = {
        "id": svg_num,
        "viewBoxWidth": viewBox_width,
        "viewBoxHeight": viewBox_height,
        "slots": slots,
        "backgroundUrl": f"Template_V1/svg_wallpaper/{bg_file}",
        "stickerUrl": f"Template_V1/svg_wallpaper/{sticker_file}",
    }
    # Lưu vào file JSON
    output_file = os.path.join(svg_path, f"wallpaper_{svg_num}.json")
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(wallpaper_data, f, indent=2, ensure_ascii=False)
    
    print(f"✅ Tạo: {output_file} ({len(slots)} slots)")

print("🎉 Hoàn thành tạo tất cả file JSON!")