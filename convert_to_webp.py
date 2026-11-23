import os
from PIL import Image
from pathlib import Path

def convert_images_to_webp(theme_path, output_folder='theme_webp'):
    """
    Chuyển đổi tất cả ảnh trong template_V1 sang định dạng WebP
    """
    theme_dir = Path(theme_path)
    output_dir = Path(output_folder)
    
    # Tạo folder output nếu chưa tồn tại
    output_dir.mkdir(exist_ok=True)
    
    image_extensions = ('.jpg', '.jpeg', '.png', '.gif', '.bmp')
    
    converted_count = 0
    error_count = 0
    
    print(f"Bắt đầu quét thư mục: {theme_dir}")
    print(f"Lưu file WebP vào: {output_dir.absolute()}")
    print("=" * 60)
    
    for image_file in theme_dir.rglob('*'):
        if image_file.suffix.lower() in image_extensions:
            try:
                # Mở ảnh
                img = Image.open(image_file)
                
                # Tạo cấu trúc thư mục giống như gốc
                relative_path = image_file.relative_to(theme_dir)
                output_subdir = output_dir / relative_path.parent
                output_subdir.mkdir(parents=True, exist_ok=True)
                
                # Tạo đường dẫn cho file WebP mới
                webp_path = output_subdir / image_file.stem
                webp_path = webp_path.with_suffix('.webp')
                
                # Chuyển đổi sang WebP
                img.save(webp_path, 'WEBP', quality=85)
                
                print(f"✓ Converted: {relative_path} → {webp_path.name}")
                converted_count += 1
                
            except Exception as e:
                print(f"✗ Error converting {image_file.name}: {e}")
                error_count += 1
    
    print("=" * 60)
    print(f"\nTổng ảnh đã chuyển: {converted_count}")
    print(f"Lỗi: {error_count}")

# Sử dụng
if __name__ == "__main__":
    convert_images_to_webp(r'c:\diy_widget_data\Template_V1')
