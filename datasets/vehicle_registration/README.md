# Vehicle Registration Certificate Dataset

本目录用于整本机动车登记证书多页手机拍照场景。目标是抽取关键字段及登记业务记录，并按 document 汇总为结构化 JSON。

## 隐私
- 仅使用获得合法授权的数据；证书包含个人信息、地址、VIN 等敏感信息。
- 原始图片、真实姓名/地址/证件号码、未经脱敏的标注文件不得提交 Git。
- 原图保存在受控存储；仓库仅保存 schema、配置、脱敏样例和工具。
- 训练/验证/测试必须按 document_id 分组，同一本证书的所有页面只能属于一个 split。

## 标注原则
1. raw_text 忠实于图像可见内容，不擅自纠错；normalized_value 单独保存。
2. 不确定字符标记 uncertain，不猜测；关键字段建议人工复核。
3. bbox 使用原图像素坐标 [x_min, y_min, x_max, y_max]。
4. 字段状态：present、missing、unreadable、not_applicable、not_processed。
5. 页面类型与登记记录类型分开，同页可包含多个业务事项。
6. 字段候选需用实际证书版本逐页核验后冻结。

## 初始字段候选（待样本核验）
车辆信息：certificate_number、owner、owner_address、vehicle_type、brand_model、vehicle_manufacturer、vin、engine_number、body_color、fuel_type、displacement_power、manufacture_date、registration_date、issue_date。
登记事项：initial_registration、transfer_records、change_records、mortgage_records、pledge_records；记录项可包含 registration_authority、record_date、record_content。
这不是覆盖所有年份、地区和版式的法定字段全集，遇到版式差异应版本化扩展字段字典。

## 划分
建议先按 document_id 分组，再按约 70/15/15 分配 train/val/test。报告同时披露证书数、页面数和版本分布。

## 检查
python scripts/check_registration_dataset.py --root datasets/vehicle_registration
