#!/bin/bash
# GitHub Pages 部署命令

# 1. 初始化Git仓库
git init

# 2. 添加所有文件
git add .

# 3. 提交文件
git commit -m "Add price audit system - 数字关爱平台价格审核系统"

# 4. 添加远程仓库（替换 yourusername 为您的GitHub用户名）
git remote add origin https://github.com/yourusername/price-audit-system.git

# 5. 推送到GitHub
git branch -M main
git push -u origin main

echo "✅ 文件已上传到GitHub仓库"
echo "📝 接下来需要在GitHub网站上启用Pages功能"