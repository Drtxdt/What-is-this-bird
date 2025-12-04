# What-is-this-bird

## 这是什么

本项目是基于YOLOv5训练的一种鸟类预测模型，使用数据集为 CUB_200_2010 ,这个数据集中收录了整整200中常见的鸟类

## 快速开始

本项目的核心文件是 `"\runs\train\exp11\weights\best.pt"`。为了防止丢失，你也可以在顶级目录下找到它。也就是说，如果你熟悉YOLO，你可以只下载这一个文件，然后使用YOLO官方的 `detect.py`预测即可。

本仓库也将本人亲自清洗和标注的数据集放了上去，所以总量非常非常大

如果你的电脑有超过15的存储空间，你可以克隆本仓库：

```bash
git clone https://github.com/Drtxdt/What-is-this-bird.git
```

并从Release部分下载我拆分好的数据集

然后切换工作目录：

```bash
cd What-is-this-bird
```

安装依赖：

```bash
pip install -r requirements.txt
```

重新拼合数据集：

```python
python combine_dataset.py
```

并解压

如果你想直接预测，可以将待测图片放入 `data/images` 文件夹中，然后运行：

```bash
python detect.py
```

我已经调整好了参数，所以，如果你不清楚的话，直接运行上面的命令即可，不用加参数

如果你想训练，可以参考如下的命令

```bash
python train.py --img 640 --batch 24 --epochs 100 --data <YourPath>  --device 0  --cache disk --patience 10 --resume
```

请将`<YourPath>`替换为`"\runs\train\exp11\weights\last.pt"` 所在的实际目录位置

## 许可证

按照YOLO官方要求，作为个人学习研究用途，使用**AGPL-3.0 许可证**。

这是一种 [OSI 批准的](https://opensource.org/license/agpl-v3)开源许可证，非常适合学术研究、个人项目和测试。它促进开放协作和知识共享。详情请参阅 [LICENSE](https://github.com/ultralytics/yolov5/blob/master/LICENSE) 文件。

如果你使用了本仓库的模型文件，请务必表明出处，包括YOLO官方和我

---

本项目是一个大学生为爱发电的小作品，可能还有不完善的地方，欢迎大家为我提ISSUE或者PR

如果你认为有趣，不妨给我点一个Star，这对我来说很重要，感谢
