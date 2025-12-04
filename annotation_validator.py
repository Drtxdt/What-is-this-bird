# annotation_validator.py
import cv2
import os
from pathlib import Path

def validate_annotations(image_dir, label_dir, class_names):
    """
    可视化标注结果用于人工校验
    """
    
    # 获取所有图片和对应的标签
    image_files = list(Path(image_dir).glob("*.jpg"))
    
    for img_path in image_files:
        label_path = Path(label_dir) / f"{img_path.stem}.txt"
        
        if not label_path.exists():
            print(f"警告: {img_path.name} 没有对应的标签文件")
            continue
            
        # 读取图片
        img = cv2.imread(str(img_path))
        if img is None:
            continue
            
        img_height, img_width = img.shape[:2]
        
        # 读取标签
        with open(label_path, 'r') as f:
            lines = f.readlines()
        
        # 绘制边界框
        for line in lines:
            parts = line.strip().split()
            if len(parts) != 5:
                continue
                
            class_id, x_center, y_center, width, height = map(float, parts)
            
            # 转换为像素坐标
            x_center_px = int(x_center * img_width)
            y_center_px = int(y_center * img_height)
            width_px = int(width * img_width)
            height_px = int(height * img_height)
            
            # 计算边界框角点
            x_min = x_center_px - width_px // 2
            y_min = y_center_px - height_px // 2
            x_max = x_center_px + width_px // 2
            y_max = y_center_px + height_px // 2
            
            # 绘制边界框
            cv2.rectangle(img, (x_min, y_min), (x_max, y_max), (0, 255, 0), 2)
            
            # 添加类别标签
            class_name = class_names[int(class_id)] if int(class_id) < len(class_names) else f"Class {int(class_id)}"
            cv2.putText(img, class_name, (x_min, y_min-10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        
        # 显示图片
        cv2.imshow("Annotation Validation", img)
        key = cv2.waitKey(0)
        
        if key == ord('q'):  # 按q退出
            break
        elif key == ord('d'):  # 按d删除有问题的标注
            os.remove(label_path)
            print(f"已删除: {label_path}")
    
    cv2.destroyAllWindows()