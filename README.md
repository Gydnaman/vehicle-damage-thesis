# 基于神经网络的车险理赔自动化研究

本仓库保存论文的车辆损伤识别源码、模型配置和实验结果。论文使用 CarDD 比较目标检测与实例分割模型，并在混合任务级联网络（Hybrid Task Cascade，HTC）中研究可变形卷积（DCN）与通道和空间注意力模块（CBAM）。DCN 消融实验比较了基线与四种启用范围。

## 仓库结构

| 路径 | 内容 |
| --- | --- |
| [`src/mmdet/`](src/mmdet/) | 训练项目使用的 MMDetection 源码和本地改动 |
| [`configs/`](configs/) | 模型配置，按算法分目录。DCN 和 CBAM 等骨干网络变体在 `backbone_variants/` |
| [`experiments/`](experiments/) | 11 组实验的训练日志、验证指标和现存运行配置 |
| [`results/`](results/) | 验证结果汇总、DCN 消融表和补充实验表 |
| [`examples/`](examples/) | Flask 推理示例、ReLU 绘图脚本和辅助示例 |
| [`tools/`](tools/) | 归档完整性校验脚本 |

## 查阅实验结果

- **验证指标**汇总 38 条检测与分割验证记录。`metrics_file` 指向原始 JSON Lines 日志。空白单元格表示该次记录无相应指标。Swin Transformer 实验中两份日志按时间分别保存。HTC ResNet-101 的现存日志未记录验证指标。[验证指标汇总](results/validation_metrics.csv)
- **DCN 消融实验**保留论文第四章相关工作表的原始单元格值，包含基线、DCN1 至 DCN4，以及整体和分类别指标。[DCN 消融表](results/dcn_ablation_study.csv)
- **补充实验**保留 `lbc.xls` 的 `epoch6` 和 `Output.xls` 的 `lbc_r101` 两个工作表的单元格值。`LBC` 沿用原实验代号。[第 6 轮结果](results/lbc_epoch06.csv) · [ResNet-101 结果](results/lbc_resnet101.csv)

## 数据、运行环境与恢复

CarDD 的官方获取方式、历史训练环境、配置缺口和权重状态见[复现说明](docs/reproduction.md)。MMDetection 源码附有 [Apache 2.0 许可](licenses/MMDetection-Apache-2.0.txt)。

克隆后在仓库根目录运行以下命令，核对清单中每个文件的字节数和 SHA-256。

```bash
python tools/verify_archive.py
```
