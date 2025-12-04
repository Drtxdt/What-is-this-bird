import os
import cv2
from pathlib import Path
import shutil
import yaml

def cub_auto_annotation(cub_root_path, output_path):
    """
    针对CUB数据集的智能自动标注
    利用CUB数据集的结构信息提高标注准确性
    """
    
    cub_root = Path(cub_root_path)
    output_path = Path(output_path)
    
    # 读取CUB数据集的划分信息
    images_file = cub_root / "images.txt"
    train_test_split = cub_root / "train_test_split.txt"
    bounding_boxes = cub_root / "bounding_boxes.txt"
    
    # 解析文件
    image_id_to_path = {}
    with open(images_file, 'r') as f:
        for line in f:
            img_id, img_path = line.strip().split(' ', 1)
            image_id_to_path[int(img_id)] = img_path
    
    image_id_to_split = {}
    with open(train_test_split, 'r') as f:
        for line in f:
            img_id, is_train = line.strip().split()
            image_id_to_split[int(img_id)] = int(is_train)
    
    image_id_to_bbox = {}
    with open(bounding_boxes, 'r') as f:
        for line in f:
            img_id, x, y, width, height = line.strip().split()
            image_id_to_bbox[int(img_id)] = (float(x), float(y), float(width), float(height))
    
    # 创建输出目录
    train_img_dir = output_path / "images" / "train"
    val_img_dir = output_path / "images" / "val" 
    train_label_dir = output_path / "labels" / "train"
    val_label_dir = output_path / "labels" / "val"
    
    for dir_path in [train_img_dir, val_img_dir, train_label_dir, val_label_dir]:
        dir_path.mkdir(parents=True, exist_ok=True)
    
    # 统计信息
    train_count = 0
    val_count = 0
    
    # 处理每张图片
    for img_id, img_path in image_id_to_path.items():
        # 获取原图路径
        src_img_path = cub_root / "images" / img_path
        
        if not src_img_path.exists():
            print(f"警告: 图片不存在 {src_img_path}")
            continue
        
        # 确定是训练集还是验证集
        is_train = image_id_to_split[img_id]
        img_dir = train_img_dir if is_train else val_img_dir
        label_dir = train_label_dir if is_train else val_label_dir
        
        if is_train:
            train_count += 1
        else:
            val_count += 1
        
        # 复制图片到目标目录
        dst_img_path = img_dir / Path(img_path).name
        shutil.copy2(src_img_path, dst_img_path)
        
        # 获取边界框信息
        if img_id in image_id_to_bbox:
            x, y, w, h = image_id_to_bbox[img_id]
            
            # 读取图片尺寸
            img = cv2.imread(str(src_img_path))
            if img is None:
                print(f"无法读取图片: {src_img_path}")
                continue
                
            img_height, img_width = img.shape[:2]
            
            # 转换为YOLO格式
            x_center = (x + w/2) / img_width
            y_center = (y + h/2) / img_height
            width_norm = w / img_width
            height_norm = h / img_height
            
            # 从图片路径提取类别（CUB的特殊结构）
            # 路径格式如: 001.Black_footed_Albatross/Black_Footed_Albatross_0001_796111.jpg
            class_name = Path(img_path).parent.name
            class_id = int(class_name.split('.')[0]) - 1  # 转换为0-based索引
            
            # 写入标签文件
            label_file = label_dir / f"{Path(img_path).stem}.txt"
            with open(label_file, 'w') as f:
                f.write(f"{class_id} {x_center:.6f} {y_center:.6f} {width_norm:.6f} {height_norm:.6f}\n")
            
            print(f"处理: {img_path} -> 类别 {class_id}")
    
    print(f"\n处理完成!")
    print(f"训练集图片: {train_count} 张")
    print(f"验证集图片: {val_count} 张")
    print(f"输出目录: {output_path}")

def create_dataset_yaml(output_path, cub_root_path):
    """
    创建YOLOv5格式的数据集配置文件
    """
    # 读取类别名称
    classes_file = Path(cub_root_path) / "classes.txt"
    class_names = {}
    
    with open(classes_file, 'r') as f:
        for line in f:
            if line.strip():
                class_id, class_name = line.strip().split(' ', 1)
                class_names[int(class_id)] = class_name
    
    # 生成YAML内容
    yaml_content = f"""# CUB-200-2011 数据集配置文件
path: {Path(output_path).absolute()}

# 训练/验证集路径
train: images/train
val: images/val

# 类别数量
nc: {len(class_names)}

# 类别名称
names:
"""
    
    # 按类别ID排序输出
    for class_id in sorted(class_names.keys()):
        yaml_index = class_id - 1  # YAML中从0开始编号
        yaml_content += f"  {yaml_index}: {class_names[class_id]}\n"
    
    # 写入YAML文件
    yaml_file = Path(output_path) / "cub200.yaml"
    with open(yaml_file, 'w', encoding='utf-8') as f:
        f.write(yaml_content)
    
    print(f"数据集配置文件已创建: {yaml_file}")

# 使用示例
if __name__ == "__main__":
    # 修改为你的实际路径
    cub_dataset_path = r"E:\my_code\What-is-this-bird\CUB_200_2011"
    output_dataset_path = r"E:\my_code\What-is-this-bird\cub_yolo_dataset"
    
    # 运行自动标注
    cub_auto_annotation(cub_dataset_path, output_dataset_path)
    
    # 创建数据集配置文件
    create_dataset_yaml(output_dataset_path, cub_dataset_path)