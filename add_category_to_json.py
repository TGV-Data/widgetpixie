import json

# Đọc file JSON hiện tại
with open(r"c:\diy_widget_data\theme_list_2.json", 'r', encoding='utf-8') as f:
    themes = json.load(f)

# Định nghĩa category cho từng range id
category_map = {
    "cartoon": range(1, 10),      # 1-9
    "festival": range(10, 16),    # 10-15
    "kpop": range(16, 22),        # 16-21
    "cute": range(22, 28),        # 22-27
    "aesthetic": range(28, 38),   # 28-37
    "kool": range(38, 47)         # 38-46
}

# Thêm category cho mỗi theme
for theme in themes:
    theme_id = theme["id"]
    for category, id_range in category_map.items():
        if theme_id in id_range:
            theme["category"] = category
            break

# Lưu lại file
with open(r"c:\diy_widget_data\theme_list_2.json", 'w', encoding='utf-8') as f:
    json.dump(themes, f, indent=2, ensure_ascii=False)

print("✅ Đã thêm category cho tất cả themes!")
print(f"📊 Tổng: {len(themes)} themes")