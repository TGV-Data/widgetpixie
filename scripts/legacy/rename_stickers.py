import os
import json

# Đọc file JSON hiện tại
json_file = r"c:\diy_widget_data\all_sticker_packages.json"
with open(json_file, 'r', encoding='utf-8') as f:
    packages = json.load(f)

# Đường dẫn thư mục sticker_package
base_path = r"c:\diy_widget_data\sticker_package"

# Thêm packages 18-22
for package_num in range(18, 23):
    package_folder = f"package_{package_num}"
    package_path = os.path.join(base_path, package_folder)
    
    if not os.path.exists(package_path):
        print(f"⚠️  {package_path} không tồn tại!")
        continue
    
    # Lấy danh sách file ảnh
    files = sorted([f for f in os.listdir(package_path) 
                    if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif'))])
    
    # Tạo danh sách đường dẫn
    list_stickers = [f"/sticker_package/{package_folder}/sticker_{idx}.png" 
                     for idx in range(1, len(files) + 1)]
    
    # Tạo object package
    package_obj = {
        "id": package_num,
        "category": f"Template_V1/sticker_category/sticker_category_{package_num}.png",
        "listSticker": list_stickers
    }
    
    packages.append(package_obj)
    print(f"✅ Thêm: {package_folder} ({len(files)} stickers)")

# Lưu lại file JSON
with open(json_file, 'w', encoding='utf-8') as f:
    json.dump(packages, f, indent=2, ensure_ascii=False)

print(f"\n🎉 Hoàn thành! Tổng cộng: {len(packages)} packages")