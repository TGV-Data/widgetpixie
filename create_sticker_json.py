#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import json
import os
from pathlib import Path

def create_sticker_json():
    """Tạo file JSON chứa thông tin sticker category và danh sách stickers"""
    
    # Đường dẫn đến thư mục chứa stickers
    sticker_path = Path(r"c:\diy_widget_data\sticker_package\package_1")
    
    # Kiểm tra xem thư mục có tồn tại không
    if not sticker_path.exists():
        print(f"❌ Thư mục {sticker_path} không tồn tại!")
        return False
    
    # Lấy tất cả các file PNG và sắp xếp theo số thứ tự
    png_files = []
    for file in sticker_path.glob("sticker_*.png"):
        try:
            # Lấy số thứ tự từ tên file (sticker_1.png -> 1)
            number = int(file.stem.split('_')[1])
            png_files.append((number, file.name))
        except (ValueError, IndexError):
            print(f"⚠️  Bỏ qua file không đúng định dạng: {file.name}")
    
    # Sắp xếp theo số thứ tự
    png_files.sort(key=lambda x: x[0])
    
    if not png_files:
        print("⚠️  Không tìm thấy file sticker nào trong thư mục!")
        return False
    
    print(f"🔍 Tìm thấy {len(png_files)} sticker files")
    
    # Tạo danh sách stickers với đường dẫn đúng định dạng
    list_stickers = []
    for number, filename in png_files:
        sticker_path_str = f"/sticker_package/package_1/{filename}"
        list_stickers.append(sticker_path_str)
    
    # Tạo cấu trúc JSON
    sticker_data = [
        {
            "id": 1,
            "category": "Template_V1/sticker_category/sticker_category_1.png",
            "listSticker": list_stickers
        }
    ]
    
    # Lưu ra file JSON
    output_file = Path(r"c:\diy_widget_data\sticker_package_1.json")
    
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(sticker_data, f, indent=2, ensure_ascii=False)
        
        print(f"✅ Đã tạo thành công file JSON: {output_file}")
        print(f"📄 Tổng cộng {len(list_stickers)} stickers trong category 1")
        
        # Hiển thị một phần nội dung để xem trước
        print("\n🔍 Nội dung file JSON (preview):")
        print(f"   - ID: {sticker_data[0]['id']}")
        print(f"   - Category: {sticker_data[0]['category']}")
        print(f"   - Số lượng stickers: {len(sticker_data[0]['listSticker'])}")
        print(f"   - Stickers đầu tiên: {sticker_data[0]['listSticker'][:3]}...")
        print(f"   - Stickers cuối cùng: {sticker_data[0]['listSticker'][-3:]}...")
        
        return True
        
    except Exception as e:
        print(f"❌ Lỗi khi ghi file JSON: {e}")
        return False

if __name__ == "__main__":
    try:
        success = create_sticker_json()
        if success:
            print("\n🎉 Hoàn thành tạo file JSON!")
        else:
            print("\n❌ Có lỗi xảy ra khi tạo file JSON!")
    except KeyboardInterrupt:
        print("\n\n🛑 Đã bị ngắt bởi người dùng!")
    except Exception as e:
        print(f"\n❌ Lỗi không mong muốn: {e}")
