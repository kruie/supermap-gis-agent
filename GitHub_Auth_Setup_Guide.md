# GitHub API 访问权限配置指南

## 目标
让 WorkBuddy AI 助手能够直接通过 GitHub API 创建仓库并推送代码。

---

## 方法一：使用 GitHub Personal Access Token (推荐) ✅

### 步骤 1: 创建 Personal Access Token

1. **登录 GitHub**
   - 访问 https://github.com
   - 使用你的账号登录

2. **进入设置**
   - 点击右上角头像 → **Settings**
   - 左侧菜单选择 **Developer settings**

3. **创建 Token**
   - 点击 **Personal access tokens** → **Tokens (classic)**
   - 点击 **Generate new token (classic)**

4. **配置 Token 权限**
   - **Note**: `WorkBuddy AI Agent`
   - **Expiration**: 选择有效期（建议 90 days 或 No expiration）
   - **Scopes** (勾选以下权限):
     - ✅ `repo` (完整的仓库访问权限)
     - ✅ `workflow` (GitHub Actions 权限)
     - ✅ `delete_repo` (删除仓库权限，可选)

5. **生成并保存 Token**
   - 点击 **Generate token**
   - **重要**: 复制生成的 Token（格式: `ghp_xxxxxxxxxxxx`）
   - **立即保存到安全位置**（只显示一次！）

---

### 步骤 2: 配置环境变量

#### Windows (PowerShell)

**临时配置**（当前会话有效）:
```powershell
$env:GITHUB_TOKEN = "ghp_你的Token"
```

**永久配置**（用户级别）:
```powershell
# 打开 PowerShell 配置文件
notepad $PROFILE

# 在文件中添加以下内容
$env:GITHUB_TOKEN = "ghp_你的Token"

# 保存后重启 PowerShell
```

**设置到 Git 配置**（推荐）:
```powershell
git config --global credential.helper store
git config --global user.name "你的用户名"
git config --global user.email "你的邮箱"

# 首次推送时输入密码为: ghp_你的Token
```

---

## 方法二: 使用 GitHub CLI (gh) 🛠️

### 步骤 1: 安装 GitHub CLI

**Windows (使用 winget)**:
```powershell
winget install --id GitHub.cli
```

**下载安装包**:
- 访问: https://cli.github.com/
- 下载 Windows 版本安装包

### 步骤 2: 登录

```powershell
gh auth login
```

**按提示选择**:
1. What account do you want to log into? → `GitHub.com`
2. What is your preferred protocol? → `HTTPS`
3. Authenticate Git with your GitHub credentials? → `Yes`
4. How would you like to authenticate? → `Login with a web browser`

**然后会打开浏览器**，授权后即完成登录。

### 步骤 3: 验证登录

```powershell
gh auth status
```

---

## 方法三: 使用 SSH 密钥 🔐

### 步骤 1: 生成 SSH 密钥

```powershell
ssh-keygen -t ed25519 -C "你的邮箱"
```

**按提示操作**:
- 默认路径: `C:\Users\你的用户名\.ssh\id_ed25519`
- 可以不设置密码（直接回车）

### 步骤 2: 添加到 GitHub

1. **复制公钥**:
   ```powershell
   cat $env:USERPROFILE\.ssh\id_ed25519.pub
   ```

2. **添加到 GitHub**:
   - 访问 https://github.com/settings/keys
   - 点击 **New SSH key**
   - **Title**: `WorkBuddy AI Agent`
   - **Key**: 粘贴刚才复制的公钥
   - 点击 **Add SSH key**

### 步骤 3: 测试连接

```powershell
ssh -T git@github.com
```

成功会看到: `Hi kruie! You've successfully authenticated...`

---

## 🎯 推荐方案

**方法二 (GitHub CLI)** 是最简单的方式:

```powershell
# 一行命令完成登录
gh auth login

# 验证
gh auth status
```

然后我就可以使用 `gh` 命令直接创建仓库了！

---

## 🚀 登录完成后

告诉我你使用哪种方法完成了配置，我会帮你：

1. 创建 `supermap-gis-agent` 仓库
2. 推送 v2.0 优化架构文档
3. 更新现有的三个仓库

---

## 🔒 安全提醒

- ✅ Token 或 SSH 密钥要妥善保管
- ✅ 不要在聊天中直接粘贴完整的 Token
- ✅ 定期更新 Token 和密钥
- ✅ 使用最小权限原则

---

## 📝 配置验证清单

- [ ] GitHub Personal Access Token 已创建
- [ ] Token 权限包含 `repo`
- [ ] 环境变量 `GITHUB_TOKEN` 已设置
- [ ] 或者 GitHub CLI 已登录成功
- [ ] 测试 GitHub API 访问成功

**完成后告诉我，我会立即创建仓库并推送代码！**
