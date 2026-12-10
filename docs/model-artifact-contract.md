# 模型制品契约（初版）

本契约用于连接 ai-model-training 与 ai-model-serving。当前为初版规范，字段可在真实模型接入后演进；变更需更新契约版本。

## 目录建议

    model-package/
    ├── model.onnx
    ├── manifest.yaml
    ├── input_schema.json
    ├── output_schema.json
    ├── preprocessing.md
    ├── postprocessing.md
    ├── labels.txt
    └── evaluation/
        └── report.json

并非所有模型都需要 labels.txt；具体文件由模型任务类型决定。

## manifest.yaml 示例

    contract_version: "1.0"
    model:
      id: "ocr.text-recognition.example"
      name: "Example OCR Recognizer"
      version: "0.1.0"
      task: "text_recognition"
      framework: "pytorch"
      format: "onnx"
      artifact: "model.onnx"
    runtime:
      recommended: "onnxruntime"
      providers:
        - "CPUExecutionProvider"
    io:
      input_schema: "input_schema.json"
      output_schema: "output_schema.json"
    preprocessing:
      document: "preprocessing.md"
    postprocessing:
      document: "postprocessing.md"
    evaluation:
      report: "evaluation/report.json"
      metrics: {}
    provenance:
      training_code_revision: ""
      dataset_versions: []
      created_at: ""

## 契约要求

- 模型 ID 全局稳定，模型版本不可覆盖；新模型使用新版本。
- 必须明确输入输出的数据类型、形状、颜色通道、归一化和动态维度约束。
- 必须说明预处理、后处理、字符集/标签映射及依赖版本。
- 评测报告需记录数据集版本、评测集划分、指标和评测代码版本。
- 不在制品中携带原始敏感业务数据、个人信息或未经授权的样本。
- 推理中心导入模型时先做结构、文件、Schema 和运行时兼容性校验。