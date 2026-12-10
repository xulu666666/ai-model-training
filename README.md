# OCR CPU Lab

面向垂直业务场景的 CPU 专用 OCR 小模型实验工程。第一阶段聚焦场景专用文字检测/识别模型训练、评测、ONNX 导出与 CPU 基准测试。

## 目标

- 每个场景独立配置字符集、数据集、模型权重与评测结果。
- 支持 PyTorch 训练、预训练微调与后续蒸馏扩展。
- 支持 TSV 标注、数据集校验、CER/整字段准确率评测。
- 支持 ONNX 导出和 ONNX Runtime CPU 基准测试。
- 原始证件、银行卡及个人信息数据不得提交 Git；请使用授权数据并脱敏。

## 当前基线

首版提供 CRNN + CTC 单行文本识别基线。它不是完整证照 OCR：整图检测、版面定位、矫正和字段解析后续逐步加入。可先裁剪 VIN、车牌、银行卡号等目标区域训练识别器。

## VIN 挡风玻璃场景

当前 VIN 识别第一场景定义为：从车辆前方透过挡风玻璃，识别仪表台前方可视 VIN 铭牌/窗口中的 17 位字符。车架冲压号、车门标签和证件上的 VIN 不混入该场景训练集。

数据集候选、许可核验要点、YOLO 检测框裁剪及人工转录流程见 [datasets/vin_windshield/README.md](datasets/vin_windshield/README.md)。公开候选目前主要提供检测框，不应当作已配对完整 VIN 字符串的 OCR 数据集。

## 快速开始

```bash
bash scripts/setup_venv.sh
source .venv/bin/activate
python scripts/make_toy_dataset.py --scene vin_windshield --count 120
python scripts/check_dataset.py --config configs/scenes/vin.yaml --split train
python -m ocr_cpu_lab.train --config configs/scenes/vin.yaml --output runs/vin_windshield/smoke
```

合成数据只验证训练链路，不代表真实识别效果。真实数据格式为 UTF-8 TSV，每行 `image_path<TAB>label`，图片放在对应数据目录。

## 数据集

查看 `datasets/registry.yaml`。下载前必须核对官方来源、许可证、商业使用限制和数据隐私要求。不要把原始敏感证件图像或真实证件号码提交到仓库。

## 目录

- `configs/scenes/`：场景独立配置
- `ocr_cpu_lab/`：数据、模型、训练、评测、导出
- `datasets/`：公开数据集注册表及格式说明
- `scripts/`：环境初始化、数据下载、数据校验、合成 smoke test
- `tests/`：基础单元测试

## 后续路线

1. VIN / 车牌 / 银行卡专用识别基线
2. SVTR-Tiny、PP-OCR 轻量识别器对照
3. 检测与识别组合、整字段准确率评测
4. INT8 量化、CPU 延迟 / 内存 / 吞吐基准
5. 蒸馏和更多证照场景
