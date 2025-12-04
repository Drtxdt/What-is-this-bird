import torch
import torch.serialization

# 方法1：使用weights_only=False（推荐，因为您信任自己的权重文件）
try:
    # 添加安全全局变量
    from models.yolo import DetectionModel
    torch.serialization.add_safe_globals([DetectionModel])
    
    # 加载权重文件
    ckpt = torch.load('runs/train/exp11/weights/last.pt', weights_only=False)
    
    print("原始epoch数:", ckpt.get('epoch', '未找到'))
    
    # 修正epoch数为10（根据您实际训练的epoch数）
    ckpt['epoch'] = 10
    print("修正后的epoch数:", ckpt['epoch'])
    
    # 保存修复后的权重
    torch.save(ckpt, 'runs/train/exp11/weights/last_fixed.pt')
    print("权重文件修复成功！")
    
except Exception as e:
    print(f"方法1失败: {e}")
    
    # 方法2：使用更兼容的方式
    try:
        # 使用map_location和pickle_module
        ckpt = torch.load('runs/train/exp11/weights/last.pt', 
                         map_location='cpu', 
                         weights_only=False,
                         pickle_module=__import__('pickle'))
        
        print("原始epoch数:", ckpt.get('epoch', '未找到'))
        ckpt['epoch'] = 10
        torch.save(ckpt, 'runs/train/exp11/weights/last_fixed.pt')
        print("权重文件修复成功！")
        
    except Exception as e2:
        print(f"方法2也失败: {e2}")
        
        # 方法3：使用YOLOv5自带的加载方式
        try:
            from utils.torch_utils import attempt_load
            model = attempt_load('runs/train/exp11/weights/last.pt', map_location='cpu')
            
            # 创建一个新的检查点
            ckpt = {
                'epoch': 10,
                'best_fitness': model.model[-1].best_fitness.item() if hasattr(model.model[-1], 'best_fitness') else 0.7,
                'model': model.model.state_dict() if hasattr(model, 'model') else model.state_dict(),
                'optimizer': None,  # 优化器状态会丢失，但可以重新开始
                'ema': None,
            }
            
            torch.save(ckpt, 'runs/train/exp11/weights/last_fixed.pt')
            print("权重文件修复成功（但优化器状态已重置）！")
            
        except Exception as e3:
            print(f"所有方法都失败: {e3}")