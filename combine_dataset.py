import os
import glob

def combine_split_files(prefix="cub_yolo_dataset.zip.part", output_file="cub_yolo_dataset.zip"):
    """
    合并使用 split 命令拆分的文件
    适用于 .partaa, .partab, .partac 等格式
    """
    
    print("🔍 正在查找部分文件...")
    
    # 获取所有部分文件
    part_files = []
    for letter1 in 'abcdefghijklmnopqrstuvwxyz':
        for letter2 in 'abcdefghijklmnopqrstuvwxyz':
            filename = f"{prefix}{letter1}{letter2}"
            if os.path.exists(filename):
                part_files.append(filename)
    
    # 按字母顺序排序
    part_files.sort()
    
    if not part_files:
        print("❌ 未找到部分文件！")
        print("请确保脚本与部分文件在同一目录下")
        return False
    
    print(f"📁 找到 {len(part_files)} 个部分文件:")
    for i, file in enumerate(part_files, 1):
        size = os.path.getsize(file) / (1024 * 1024)  # 转换为MB
        print(f"  {i:2d}. {file} ({size:.1f} MB)")
    
    # 检查输出文件是否已存在
    if os.path.exists(output_file):
        response = input(f"⚠️  输出文件 {output_file} 已存在，是否覆盖？(y/n): ")
        if response.lower() != 'y':
            print("❌ 合并取消")
            return False
    
    print(f"\n🔄 开始合并文件到: {output_file}")
    
    try:
        with open(output_file, 'wb') as outfile:
            total_size = 0
            for i, part_file in enumerate(part_files, 1):
                print(f"📥 合并中... ({i}/{len(part_files)}) {part_file}")
                
                with open(part_file, 'rb') as infile:
                    while True:
                        chunk = infile.read(8192)  # 8KB 块读取
                        if not chunk:
                            break
                        outfile.write(chunk)
                        total_size += len(chunk)
                
                # 显示进度
                progress = (i / len(part_files)) * 100
                print(f"📈 进度: {progress:.1f}%")
        
        # 验证合并结果
        final_size = os.path.getsize(output_file)
        print(f"\n✅ 合并完成！")
        print(f"📊 最终文件大小: {final_size / (1024 * 1024 * 1024):.2f} GB")
        print(f"📁 输出文件: {output_file}")
        
        # 验证完整性（可选）
        expected_size = sum(os.path.getsize(f) for f in part_files)
        if final_size == expected_size:
            print("✅ 文件完整性验证通过")
        else:
            print(f"⚠️  文件大小不匹配: 期望 {expected_size}, 实际 {final_size}")
        
        return True
        
    except Exception as e:
        print(f"❌ 合并过程中出现错误: {e}")
        return False

def check_file_integrity(filename):
    """检查文件完整性"""
    if os.path.exists(filename):
        size = os.path.getsize(filename)
        print(f"🔍 文件 {filename} 大小: {size / (1024 * 1024 * 1024):.2f} GB")
        return True
    return False

if __name__ == "__main__":
    print("=" * 50)
    print("🔧 CUB YOLO 数据集合并工具")
    print("=" * 50)
    
    # 检查当前目录下的部分文件
    combine_split_files()
    
    input("\n按回车键退出...")