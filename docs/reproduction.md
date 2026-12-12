# 实验复现说明

## CarDD 数据集

CarDD 由 Xinkuang Wang、Wenjing Li 和 Zhongcheng Wu 发布，论文 DOI 为 `10.1109/TITS.2023.3258480`。按项目页的申请说明获取数据，并保留发布包内 `CarDD_COCO/` 和 `CarDD_SOD/` 的目录结构。[CarDD 项目页](https://cardd-ustc.github.io/) · [官方 GitHub](https://github.com/CarDD-USTC/CarDD-USTC.github.io) · [许可表](https://cardd-ustc.github.io/docs/CarDD_license.pdf)

原项目的 `CarDamageDetection/CarDD_release/` 保存发布包，`CDD/data/` 保存实验副本。实验副本的 3,761 个文件均已从本地发布包重建并通过 SHA-256 校验。另存的 `CarDD恢复映射.tsv` 中，`CarDD_release_path` 相对于发布包根目录，`CDD_data_path` 相对于原 `CDD/data/`。配置中常见的数据根路径是 `data/coco/`，复现时须检查标注、图片和语义分割目录是否与所选配置一致。

## 历史环境和配置

| 依赖 | 训练日志记录 |
| --- | --- |
| Python | `3.8.10` |
| PyTorch | `1.7.0+cu110` |
| MMCV | `1.7.2` |
| MMDetection | `2.26.0+1cc8e0f` |

`src/mmdet/version.py` 标记为 `2.25.2`，与日志记录的版本有差异。要在兼容环境中使用该源码，将仓库的 `src/` 加入 `PYTHONPATH`，使 `mmdet` 从这里导入。[MMDetection 官方仓库](https://github.com/open-mmlab/mmdetection)

- `configs/_base_/` 包含通用模型、数据和训练计划配置。`configs/htc/` 等目录包含对应模型的配置。`configs/backbone_variants/` 包含以 Mask R-CNN 为基底的 ResNet-50 CBAM、PVTv2-B4 和 Swin-T 变体。
- `configs/legacy/autodl/` 保存原始 AutoDL 配置，包含指向旧训练环境的绝对路径。部分模型配置引用的上游 `*_1x_coco.py` 文件也未随原归档保存。使用这些配置前，需从匹配的上游版本补齐基础配置，并核对数据、权重和输出路径。
- `experiments/<算法>_<骨干网络>/config.py` 保存当次运行的配置快照（若有）。`training_YYYY-MM-DD_HHMMSS.log` 是原始文本日志，`metrics_YYYY-MM-DD_HHMMSS.jsonl` 是原始逐行 JSON 日志。文件内容保留原样，日志时间取自原文件名。

## 训练权重与推理示例

训练配置引用的 `epoch_12.pth` 和推理示例使用的 `model.pth` 在原目录中均未找到。现存四个预训练权重留在原目录。

`examples/inference_api.py` 保存原 Flask 推理示例。该脚本从当前工作目录加载配套的 `model.pth`。归档校验覆盖文件完整性，训练和推理由于缺少完整依赖和配套权重，未执行端到端验证。
