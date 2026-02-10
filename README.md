# ❤️ 数字关爱平台 - 商家捐赠物价格审核系统

一个专为数字关爱平台设计的智能价格审核系统，结合AI智能分析与人工审核，确保商家捐赠物价格合理公正。

## 🌟 核心功能

### 1. AI智能分析
- **风险等级评估**: 自动识别高/中/低风险价格申报
- **价格异常检测**: 对比市场价格，检测异常溢价（含区域价格对比）
- **商家历史分析**: 分析商家历史提交记录和信用评级
- **智能建议**: 基于多维数据给出审核建议

### 2. 多维度价格对比
- **申报价格**: 商家提交的捐赠物价格
- **市场均价**: 全市场同类商品平均价格
- **同区域均价**: 相同区域同类商品平均价格
- **商家历史均价**: 该商家历史提交的同类商品均价
- **平台建议价**: 基于AI分析的合理价格建议
- **可视化图表**: Chart.js柱状图展示，标注价格和百分比差异

### 3. 人工审核交互
- **三种审核操作**: 通过审核、驳回申请、要求补充信息
- **快捷键支持**: Ctrl+1/2/3快速操作
- **审核意见**: 必填审核意见，记录审核理由
- **审核队列**: 待审核列表，支持风险等级标识

### 4. 灵活录入方式
- **拍照上传**: OCR自动识别商品信息（名称、价格、规格、品牌）
- **手动录入**: 表单录入商品详细信息
- **商家选择**: 从已录入商家列表快速选择，无需重复填写商家信息

### 5. 用户体验优化
- **响应式设计**: 适配桌面和移动端
- **实时通知**: 操作结果即时反馈
- **拖拽上传**: 支持拖拽图片上传
- **数据可视化**: 直观的价格对比图表

## 🚀 快速开始

### 在线访问
直接访问GitHub Pages部署的系统：
```
https://你的用户名.github.io/price-audit-system/
```

### 本地运行
```bash
# 克隆仓库
git clone https://github.com/你的用户名/price-audit-system.git
cd price-audit-system

# 直接打开HTML文件
open complete-audit-system.html

# 或使用简单HTTP服务器
python -m http.server 8080
# 访问 http://localhost:8080/complete-audit-system.html
```

### 主要文件说明
- `complete-audit-system.html` - 完整的价格审核系统（主文件）
- `price-collector.html` - 价格收集工具界面
- `price-collector-backend.py` - 后端API服务（可选）
- `index.html` - 项目首页

## 📋 系统特色

### 价格对比可视化
使用Chart.js绘制柱状图，直观展示：
- 每个价格类别的具体金额（如 ¥89.00）
- 相对市场价的百分比差异（如 +36.9%）
- 颜色区分：红色表示高于市场价，绿色表示低于或等于市场价

### AI风险评估
智能分析系统自动评估：
- **价格异常检测**
  - 与市场价对比分析
  - 区域价格对比（作为子项）
- **商家历史分析**
  - 历史溢价率统计
  - 定价趋势分析
  - 信用等级评估

### 审核操作流程
1. 查看待审核列表（按风险等级排序）
2. 查看商品信息和AI分析结果
3. 参考多维度价格对比图表
4. 查看商家历史记录
5. 填写审核意见
6. 执行审核操作（通过/驳回/要求补充）

## 🛠️ 技术栈

### 前端技术
- **HTML5 + CSS3**: 现代化响应式界面
- **原生JavaScript**: 无框架依赖，轻量高效
- **Chart.js**: 价格对比数据可视化
- **模态框交互**: 流畅的用户体验

### 设计特点
- **渐变色设计**: 视觉吸引力强
- **卡片式布局**: 信息层次清晰
- **快捷键支持**: 提高审核效率
- **拖拽上传**: 便捷的图片上传体验
- **实时通知**: 即时操作反馈

### 未来扩展（可选）
- 后端API: Python Flask/FastAPI
- 数据库: MongoDB/PostgreSQL
- 缓存: Redis
- OCR服务: 百度OCR/腾讯OCR
- 价格数据源: 电商API对接

## 📸 功能截图

### 主要界面
- 待审核列表（侧边栏）
- 商品信息卡片
- 价格对比图表（带数字和百分比标注）
- AI风险评估
- 商家历史分析
- 人工审核操作区

### 录入界面
- 拍照上传OCR识别
- 手动表单录入
- 商家选择下拉菜单

## ⚙️ 自定义配置

### 修改价格数据
在`complete-audit-system.html`中找到`priceData`对象：
```javascript
const priceData = {
    declared: 89.00,      // 申报价格
    market: 65.00,        // 市场均价
    regional: 62.50,      // 同区域均价
    history: 78.00,       // 商家历史均价
    suggested: 68.00      // 平台建议价
};
```

### 修改风险阈值
在AI风险评估部分调整预警阈值（默认30%）。

### 添加商家
在商家选择下拉菜单中添加更多商家选项。

## 🚢 GitHub部署步骤

### 1. 创建GitHub仓库
1. 登录GitHub，点击右上角"+"，选择"New repository"
2. 仓库名称：`price-audit-system`
3. 设置为Public（公开）
4. 不要勾选"Initialize with README"（我们已有README）
5. 点击"Create repository"

### 2. 推送代码到GitHub
```bash
# 初始化Git仓库
git init

# 添加所有文件
git add .

# 提交
git commit -m "Initial commit: 数字关爱平台价格审核系统"

# 关联远程仓库（替换为你的用户名）
git remote add origin https://github.com/你的用户名/price-audit-system.git

# 推送到GitHub
git branch -M main
git push -u origin main
```

### 3. 启用GitHub Pages
1. 进入仓库，点击"Settings"
2. 左侧菜单选择"Pages"
3. Source选择"main"分支
4. 文件夹选择"/ (root)"
5. 点击"Save"
6. 等待几分钟后，访问：`https://你的用户名.github.io/price-audit-system/complete-audit-system.html`

### 4. 设置默认页面（可选）
如果希望首页直接显示审核系统，将`complete-audit-system.html`重命名为`index.html`。

## 🤝 贡献指南

1. Fork 本项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开 Pull Request

## 📄 许可证

本项目采用 MIT 许可证

## ⚠️ 使用说明

本系统为演示项目，展示价格审核系统的前端交互：
- 当前为静态演示，价格数据为模拟数据
- OCR识别功能需要对接后端API
- 商家数据和历史记录需要连接数据库
- 实际使用需要根据业务需求进行定制开发

## 📞 联系方式

如有问题或建议，欢迎提交Issue或Pull Request。

---

**致谢**: 感谢数字关爱平台项目组的需求支持和反馈。