# 🌐 价格审核系统部署指南

## 快速部署方案

### 方案1：Netlify 一键部署（推荐）

1. **访问 Netlify**：https://www.netlify.com
2. **拖拽部署**：
   - 将整个项目文件夹拖拽到 Netlify 部署区域
   - 系统会自动生成一个链接，如：`https://wonderful-price-audit-123456.netlify.app`

### 方案2：GitHub Pages 部署

1. **创建GitHub仓库**：
   ```bash
   # 在GitHub上创建新仓库：price-audit-system
   ```

2. **上传文件**：
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/yourusername/price-audit-system.git
   git push -u origin main
   ```

3. **启用GitHub Pages**：
   - 进入仓库设置 → Pages
   - 选择 main 分支
   - 访问：`https://yourusername.github.io/price-audit-system/`

### 方案3：Vercel 部署

1. **访问 Vercel**：https://vercel.com
2. **导入项目**：
   - 连接GitHub仓库或直接上传文件
   - 自动部署生成链接

## 📁 需要上传的文件

确保包含以下文件：
- `index.html` - 主页面
- `styles.css` - 样式文件  
- `script.js` - 交互脚本
- `price-collector.html` - 价格收集页面（可选）

## 🔧 部署后配置

### 自定义域名（可选）
大部分平台都支持绑定自定义域名：
- 例如：`audit.your-domain.com`

### HTTPS 安全
所有推荐的平台都自动提供HTTPS证书

## 📱 移动端适配

系统已经完全适配移动端，部署后可以在手机上正常使用。

## 🎯 演示链接示例

部署成功后，您会得到类似这样的链接：
- Netlify: `https://price-audit-system-demo.netlify.app`
- GitHub Pages: `https://username.github.io/price-audit-system`
- Vercel: `https://price-audit-system.vercel.app`

## 💡 快速测试

部署完成后，您可以：
1. 在浏览器中打开链接
2. 测试所有交互功能
3. 在手机上访问测试移动端体验
4. 分享链接给团队成员

## 🔄 更新部署

当需要更新系统时：
- **Netlify**: 重新拖拽文件夹
- **GitHub Pages**: 推送新代码到仓库
- **Vercel**: 自动检测GitHub更新并重新部署

## 📞 技术支持

如果在部署过程中遇到问题，可以：
1. 查看平台的官方文档
2. 检查文件路径是否正确
3. 确认所有依赖文件都已上传