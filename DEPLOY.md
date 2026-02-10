# 🚀 GitHub Pages 部署指南

## 📋 部署步骤

### 第一步：创建GitHub仓库

1. **登录GitHub**
   - 访问 https://github.com
   - 使用您的账号登录

2. **创建新仓库**
   - 点击右上角的 `+` 按钮
   - 选择 `New repository`
   - 仓库名称：`price-audit-system`（或您喜欢的名称）
   - 描述：`数字关爱平台 - 商家捐赠物价格审核系统`
   - 选择 `Public`（公开）
   - **不要**勾选 "Add a README file"（我们已经有了）
   - **不要**勾选 "Add .gitignore"（我们已经有了）
   - 点击 `Create repository`

### 第二步：推送代码到GitHub

复制以下命令并在终端中执行（请替换 `你的用户名` 为您的GitHub用户名）：

```bash
# 进入项目目录
cd /Users/suriwang/codebuddy/20260210145252

# 关联远程仓库（替换为你的GitHub用户名）
git remote add origin https://github.com/你的用户名/price-audit-system.git

# 推送到GitHub
git branch -M main
git push -u origin main
```

**示例**：如果您的GitHub用户名是 `zhangsan`，命令应该是：
```bash
git remote add origin https://github.com/zhangsan/price-audit-system.git
git branch -M main
git push -u origin main
```

### 第三步：配置GitHub Pages

1. **进入仓库设置**
   - 在GitHub仓库页面，点击 `Settings`（设置）

2. **找到Pages设置**
   - 在左侧菜单中找到并点击 `Pages`

3. **配置部署源**
   - **Source（源）**: 选择 `Deploy from a branch`
   - **Branch（分支）**: 选择 `main`
   - **文件夹**: 选择 `/ (root)`
   - 点击 `Save`（保存）

4. **等待部署完成**
   - GitHub会自动开始部署
   - 等待1-3分钟
   - 页面顶部会显示一个绿色的提示框，包含您的网站地址

### 第四步：访问您的网站

部署完成后，您可以通过以下地址访问：

```
https://你的用户名.github.io/price-audit-system/complete-audit-system.html
```

**示例**：如果您的用户名是 `zhangsan`，访问地址是：
```
https://zhangsan.github.io/price-audit-system/complete-audit-system.html
```

## 🎯 设置默认首页（可选）

如果您希望访问根URL就直接显示审核系统，可以重命名主文件：

```bash
cd /Users/suriwang/codebuddy/20260210145252
mv complete-audit-system.html index.html
git add .
git commit -m "设置审核系统为默认首页"
git push
```

这样访问 `https://你的用户名.github.io/price-audit-system/` 就会直接显示审核系统。

## 🔄 更新网站内容

当您修改了代码并想要更新网站时：

```bash
cd /Users/suriwang/codebuddy/20260210145252

# 查看修改状态
git status

# 添加所有修改
git add .

# 提交修改
git commit -m "描述您的修改内容"

# 推送到GitHub
git push

# 等待1-2分钟，GitHub Pages会自动更新
```

## ✅ 验证部署

### 检查部署状态
1. 进入仓库的 `Actions` 标签页
2. 查看最新的部署workflow
3. 确认状态为绿色勾号（成功）

### 测试网站功能
- [ ] 页面能正常打开
- [ ] 样式显示正确
- [ ] 图表正常渲染（Chart.js）
- [ ] 按钮交互正常
- [ ] 模态框能正常打开/关闭
- [ ] 快捷键功能正常

## 🐛 常见问题

### 问题1：推送时要求输入用户名和密码
**解决方案**：GitHub已不再支持密码认证，需要使用个人访问令牌（PAT）

1. 进入 GitHub Settings → Developer settings → Personal access tokens → Tokens (classic)
2. 点击 `Generate new token (classic)`
3. 设置过期时间和权限（至少勾选 `repo`）
4. 复制生成的token（只显示一次）
5. 推送时使用token作为密码

或者使用SSH方式：
```bash
# 使用SSH URL
git remote set-url origin git@github.com:你的用户名/price-audit-system.git
```

### 问题2：网站显示404错误
**可能原因**：
- GitHub Pages还在部署中（等待几分钟）
- 文件名拼写错误
- 分支或文件夹设置错误

**解决方案**：
1. 检查Settings → Pages中的配置
2. 确认文件确实存在于main分支
3. 等待3-5分钟后重试

### 问题3：样式或图表不显示
**可能原因**：
- CDN资源加载失败
- 浏览器缓存问题

**解决方案**：
1. 按 `Ctrl+Shift+R`（Mac: `Cmd+Shift+R`）强制刷新
2. 打开浏览器开发者工具（F12）查看控制台错误
3. 检查网络连接

### 问题4：更新没有生效
**解决方案**：
1. 确认代码已推送成功：`git log --oneline -n 1`
2. 等待GitHub Actions完成部署
3. 清除浏览器缓存
4. 检查是否有CDN缓存延迟

## 📱 分享网站

部署成功后，您可以：
- 将链接分享给团队成员
- 在README中添加演示链接
- 通过二维码分享（可用在线工具生成）

## 🔒 安全提示

- 不要在代码中包含敏感信息（API密钥、密码等）
- 如果需要保护网站，考虑使用GitHub的私有仓库功能
- 定期更新依赖包和CDN链接

## 📚 相关资源

- [GitHub Pages官方文档](https://docs.github.com/en/pages)
- [Git基础教程](https://git-scm.com/book/zh/v2)
- [Chart.js文档](https://www.chartjs.org/docs/latest/)

---

**祝您部署成功！** 🎉

如有问题，欢迎查看GitHub Issues或联系技术支持。
