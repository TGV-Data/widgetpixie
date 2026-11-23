#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import json
import os
from pathlib import Path
import re

def get_package_number(package_name):
    """Lấy số thứ tự từ tên package"""
    match = re.search(r'package_(\d+)', package_name)
    return int(match.group(1)) if match else 0

def rename_stickers_in_package(package_path):
    """Đổi tên tất cả ảnh trong một package thành sticker_1, sticker_2, ..."""
    
    # Lấy tất cả các file PNG và sắp xếp theo tên
    png_files = sorted([f for f in package_path.glob("*.png") if not f.name.startswith("sticker_")])
    
    if not png_files:
        # Kiểm tra xem đã có file sticker_ chưa
        existing_stickers = sorted([f for f in package_path.glob("sticker_*.png")])
        if existing_stickers:
            print(f"   ✅ {package_path.name} đã được đổi tên ({len(existing_stickers)} files)")
            return len(existing_stickers)
        else:
            print(f"   ⚠️  Không tìm thấy file PNG nào trong {package_path.name}")
            return 0
    
    print(f"   🔄 Đổi tên {len(png_files)} files trong {package_path.name}...")
    
    counter = 1
    success_count = 0
    
    for file in png_files:
        new_name = f"sticker_{counter}.png"
        new_path = package_path / new_name
        
        if new_path.exists():
            print(f"      ⚠️  File {new_name} đã tồn tại, bỏ qua")
        else:
            try:
                file.rename(new_path)
                success_count += 1
            except Exception as e:
                print(f"      ❌ Lỗi đổi tên {file.name}: {e}")
        
        counter += 1
    
    print(f"   ✅ Đã đổi tên thành công {success_count}/{len(png_files)} files")
    return success_count

def create_all_sticker_json():
    """Tạo file JSON cho tất cả các packages"""
    
    sticker_base_path = Path(r"c:\diy_widget_data\sticker_package")
    
    if not sticker_base_path.exists():
        print(f"❌ Thư mục {sticker_base_path} không tồn tại!")
        return False
    
    # Lấy tất cả các thư mục package và sắp xếp theo số thứ tự
    package_dirs = []
    for item in sticker_base_path.iterdir():
        if item.is_dir() and item.name.startswith('package_'):
            package_number = get_package_number(item.name)
            if package_number > 0:
                package_dirs.append((package_number, item))
    
    package_dirs.sort(key=lambda x: x[0])
    
    if not package_dirs:
        print("❌ Không tìm thấy thư mục package nào!")
        return False
    
    print(f"🔍 Tìm thấy {len(package_dirs)} packages")
    
    # Đổi tên tất cả files trong mỗi package
    print("\n📝 Bước 1: Đổi tên files trong tất cả packages...")
    package_info = []
    
    for package_number, package_path in package_dirs:
        sticker_count = rename_stickers_in_package(package_path)
        if sticker_count > 0:
            package_info.append((package_number, package_path, sticker_count))
    
    if not package_info:
        print("❌ Không có package nào chứa stickers!")
        return False
    
    # Tạo JSON data cho tất cả packages
    print(f"\n📋 Bước 2: Tạo JSON data cho {len(package_info)} packages...")
    json_data = []
    
    for package_number, package_path, sticker_count in package_info:
        # Tạo danh sách stickers
        list_stickers = []
        for i in range(1, sticker_count + 1):
            sticker_path = f"/sticker_package/package_{package_number}/sticker_{i}.png"
            list_stickers.append(sticker_path)
        
        # Tạo object JSON cho package này
        package_data = {
            "id": package_number,
            "category": f"Template_V1/sticker_category/sticker_category_{package_number}.png",
            "listSticker": list_stickers
        }
        
        json_data.append(package_data)
        print(f"   ✅ Package {package_number}: {sticker_count} stickers")
    
    # Lưu file JSON tổng hợp
    output_file = Path(r"c:\diy_widget_data\all_sticker_packages.json")
    
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(json_data, f, indent=2, ensure_ascii=False)
        
        print(f"\n✅ Đã tạo thành công file JSON: {output_file}")
        
        # Thống kê tổng quan
        total_stickers = sum(len(pkg["listSticker"]) for pkg in json_data)
        print(f"\n📊 Thống kê tổng quan:")
        print(f"   📦 Tổng số packages: {len(json_data)}")
        print(f"   🏷️  Tổng số stickers: {total_stickers}")
        print(f"   📄 File JSON: {output_file.name}")
        
        # Hiển thị thông tin từng package
        print(f"\n📋 Chi tiết từng package:")
        for pkg in json_data[:5]:  # Chỉ hiển thị 5 package đầu
            print(f"   📦 Package {pkg['id']}: {len(pkg['listSticker'])} stickers")
        
        if len(json_data) > 5:
            print(f"   ... và {len(json_data) - 5} packages khác")
        
        return True
        
    except Exception as e:
        print(f"❌ Lỗi khi ghi file JSON: {e}")
        return False

if __name__ == "__main__":
    try:
        print("🚀 Bắt đầu xử lý tất cả sticker packages...")
        success = create_all_sticker_json()
        if success:
            print("\n🎉 Hoàn thành xử lý tất cả packages!")
        else:
            print("\n❌ Có lỗi xảy ra trong quá trình xử lý!")
    except KeyboardInterrupt:
        print("\n\n🛑 Đã bị ngắt bởi người dùng!")
    except Exception as e:
        print(f"\n❌ Lỗi không mong muốn: {e}")
