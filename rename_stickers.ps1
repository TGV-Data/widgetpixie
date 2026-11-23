import os
import json
from pathlib import Path

# Đường dẫn thư mục
photo_effect_path = r"c:\diy_widget_data\Template_V1\photo_effect"

if not os.path.exists(photo_effect_path):
    print(f"❌ Thư mục {photo_effect_path} không tồn tại!")
    exit(1)

# Lấy danh sách các thư mục data_X
data_folders = sorted([f for f in os.listdir(photo_effect_path) 
                       if os.path.isdir(os.path.join(photo_effect_path, f)) and f.startswith("data_")])

if not data_folders:
    print("❌ Không tìm thấy thư mục data_!")
    exit(1)

print(f"✅ Tìm thấy {len(data_folders)} thư mục data")

result = []

for idx, folder in enumerate(data_folders):
    folder_id = idx + 1
    folder_path = os.path.join(photo_effect_path, folder)
    
    # Lấy danh sách file
    files = os.listdir(folder_path)
    
    # Lấy svg_X.svg
    list_svg = sorted([f"Template_V1/photo_effect/{folder}/{f}" 
                       for f in files if f.startswith("svg_") and f.endswith(".svg")])
    
    # Lấy cap_X.png
    list_cap = sorted([f"Template_V1/photo_effect/{folder}/{f}" 
                       for f in files if f.startswith("cap_") and f.endswith(".png")])
    
    # Lấy các file đặc biệt
    background = f"Template_V1/photo_effect/{folder}/background.png" if "background.png" in files else ""
    sticker = f"Template_V1/photo_effect/{folder}/sticker.png" if "sticker.png" in files else ""
    effect_json = f"Template_V1/photo_effect/{folder}/effect.json" if "effect.json" in files else ""
    thumbnail = f"Template_V1/photo_effect/{folder}/thumbnail.png" if "thumbnail.png" in files else ""
    
    # Tạo object
    data_obj = {
        "id": folder_id,
        "listSvg": list_svg,
        "listCap": list_cap,
        "background": background,
        "sticker": sticker,
        "effectJson": effect_json,
        "thumbnail": thumbnail
    }
    
    result.append(data_obj)
    print(f"✅ Xử lý: {folder} (SVG: {len(list_svg)}, Cap: {len(list_cap)})")

# Lưu JSON
output_file = os.path.join(r"c:\diy_widget_data", "photo_effect_data.json")
with open(output_file, 'w', encoding='utf-8') as f:
    json.dump(result, f, indent=2, ensure_ascii=False)

print(f"\n🎉 Hoàn thành! File lưu tại: {output_file}")
print(f"📊 Tổng cộng: {len(result)} effect data")