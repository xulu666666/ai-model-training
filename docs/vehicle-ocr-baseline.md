# 车牌与 VIN 的既有推理基线说明

## 当前线上/推理基线

车牌与 VIN 对外统一使用 yqtx-text，不存在独立的车牌专用模型或 VIN 专用模型。推理链路由 ai-model-serving 维护：

- 首读：RapidOCR ONNX，PP-OCRv6 small det+rec、PP-OCRv4 mobile cls，use_det=True。
- 单行 rec-only：仍为 yqtx-text，use_det=False，加载 PP-OCRv4 mobile rec 的 config-plate.yaml。
- yqtx-seal 是独立印章识别模型，与车牌/VIN 文本 OCR 分离。

模型读数由字符语法、车牌格式、VIN 17 位和适用的校验位等规则层做校验与定向重读支持。

## 本仓库配置的边界

configs/scenes/plate.yaml 与 configs/scenes/vin.yaml 当前是本仓库 CRNN+CTC 训练实验配置，不是上面 RapidOCR yqtx-text 的权重配置，也不代表当前推理服务已使用这两个 CRNN 模型。不得将训练实验配置误作为生产推理模型来源。

原始 RapidOCR ONNX 权重、字典和用户实际 config-plate.yaml 应由模型运行环境通过受控路径提供，不提交到 Git。
