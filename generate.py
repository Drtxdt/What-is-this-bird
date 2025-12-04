# 生成完整类别列表的脚本
import os

def generate_class_names(cub_root_path):
    """生成CUB-200-2011的类别名称列表"""
    classes_path = os.path.join(cub_root_path, 'classes.txt')
    
    with open(classes_path, 'r') as f:
        lines = f.readlines()
    
    class_names = {}
    for i, line in enumerate(lines):
        class_id, class_name = line.strip().split(' ', 1)
        class_names[i] = class_name
    
    return class_names

# 使用示例
cub_path = "E:\my_code\What-is-this-bird\CUB_200_2011"
class_dict = generate_class_names(cub_path)

# 输出YAML格式
for i in range(200):
    print(f"  {i}: {class_dict[i]}")  # CUB类别从1开始编号