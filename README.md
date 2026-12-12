# 基于神经网络的车险理赔自动化研究

## 代码与实验结果

- `CDD/configs/` 保存训练配置，`CDD/mmdet/` 保存实验目录使用的 MMDetection 源码与改动。源码版本文件标记为 `2.25.2`，许可见 [Apache 2.0](licenses/MMDetection-Apache-2.0.txt)。[MMDetection 官方仓库](https://github.com/open-mmlab/mmdetection)
- `CDD/trained/` 保存各次实验的原始配置、文本日志和 JSON 日志。`experiment-metrics.csv` 汇总原始 JSON 日志中已有的验证集记录。留空的指标为该次验证未报告的指标。Swin Transformer 的两个日志分别保留。HTC ResNet-101 的现存日志未包含验证指标。
- `results/` 保存 `消融实验.xls` 的 `Sheet1`、`lbc.xls` 的 `epoch6` 和 `Output.xls` 的 `lbc_r101` 的单元格值。原工作簿中的嵌入图片、格式和图表留在原目录。
- 训练日志记录的环境为 Python `3.8.10`、PyTorch `1.7.0+cu110`、MMCV `1.7.2`、MMDetection `2.26.0+1cc8e0f`。本地源码版本与日志版本有差异，复现时应先核对配置和运行环境。

## 数据集来源与目录

CarDD 由 Xinkuang Wang、Wenjing Li 和 Zhongcheng Wu 发布。按项目页的申请说明获取相应版本后，保留发布包的目录结构。论文 DOI 为 `10.1109/TITS.2023.3258480`。[CarDD 项目页](https://cardd-ustc.github.io/) · [官方 GitHub](https://github.com/CarDD-USTC/CarDD-USTC.github.io) · [许可表](https://cardd-ustc.github.io/docs/CarDD_license.pdf)

本地发布包原放置在 `CarDamageDetection/CarDD_release/`，含 `CarDD_COCO/` 和 `CarDD_SOD/`。实验用的 `CDD/data/` 包含 `annotations/` 和 `images/`。其中 3,761 个文件均可按字节数与 SHA-256 在本地 CarDD 发布包中匹配。另存的 `CarDD恢复映射.tsv` 记录了从发布包恢复实验目录的对应路径。配置内出现的 AutoDL 绝对路径需要按恢复位置调整。

## 训练检查点

现存日志和配置指向 AutoDL 的 `/root/autodl-tmp/Output/`。待找回的文件包括训练配置引用的 `epoch_12.pth` 和 `CDD/app.py` 加载的 `model.pth`。实验目录中已有的四个大权重属于预训练权重。训练检查点找回后可添加为私有 Release 附件，并记录对应实验、文件大小及 SHA-256。

## 恢复校验

从 GitHub 克隆到空目录后，在仓库根目录运行 `python verify_archive.py`。脚本逐个核对 `SHA256.tsv` 中的文件大小和 SHA-256 值。
