# QQ Email Checker

🔥 **一键查询 QQ 邮箱，掌握邮件动态！**

[![Python](https://img.shields.io/badge/Python-3.6+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/wangruixue2018/qq-email-checker?style=social)](https://github.com/wangruixue2018/qq-email-checker/stargazers)

## ✨ 功能特性

- 📧 **邮件统计** - 实时查看收件箱总数
- 📬 **未读提醒** - 快速了解未读邮件数量
- 📨 **最近邮件** - 获取最近 N 封邮件详情
- 📁 **文件夹列表** - 查看所有邮箱文件夹
- 🔒 **安全连接** - 使用 SSL 加密连接
- 🚀 **简单易用** - 一行命令即可查询

## 🚀 快速开始

### 安装

```bash
git clone https://github.com/wangruixue2018/qq-email-checker.git
cd qq-email-checker
```

### 配置

设置环境变量：

```bash
export QQ_EMAIL="你的QQ邮箱@qq.com"
export QQ_AUTH_CODE="你的QQ邮箱授权码"
```

> 💡 **如何获取授权码？**
> 1. 登录 [QQ邮箱网页版](https://mail.qq.com)
> 2. 设置 → 账户 → 开启IMAP/SMTP服务
> 3. 按提示生成授权码

### 使用

```bash
# 基本使用（显示最近5封邮件）
python3 check_qq_email.py

# 显示最近10封邮件
python3 check_qq_email.py -n 10

# 命令行参数方式
python3 check_qq_email.py -e "你的邮箱" -p "授权码" -n 5
```

## 📸 效果预览

```
🔌 正在连接 QQ 邮箱服务器...
🔐 正在登录邮箱: 1428581091@qq.com
✅ 登录成功！

📧 收件箱邮件总数: 11
📬 未读邮件数: 9

📨 最近 5 封邮件:
----------------------------------------------------------------------

[1] 📩 电子邮箱验证码
    👤 腾讯云 <noreply@tencent.com>
    📅 Sat, 7 Mar 2026 23:13:06 +0800
    📝 尊敬的腾讯云用户，您好！您的验证码是...

[2] 📩 古歌云SCTO-您的流量被重置了
    👤 古歌云 <noreply@gugeyun.com>
    📅 Fri, 06 Mar 2026 16:48:07 +0000
    📝 您的服务器流量已重置...

[3] 📩 【PMI中国】您的PMP证书即将到期，提醒您及时更新!
    👤 PMIChina <info@pmi.org>
    📅 Fri,  6 Mar 2026 15:02:35 +0800
    📝 您的PMP认证即将到期...

----------------------------------------------------------------------

📁 邮箱文件夹:
  📂 INBOX
  📂 Sent Messages
  📂 Drafts
  📂 Deleted Messages
  📂 Junk

✅ 查询完成
```

## 🔧 技术栈

- **Python 3.6+** - 核心编程语言
- **IMAP4 SSL** - 安全邮件协议
- **email** - 邮件解析库

## 📖 API 使用

作为 Python 模块导入：

```python
from check_qq_email import check_qq_email

# 查询邮箱
result = check_qq_email(
    email_address="1428581091@qq.com",
    password="your_auth_code",
    show_count=5
)

# 处理结果
if result["success"]:
    print(f"总数: {result['total']}")
    print(f"未读: {result['unread']}")
    for email in result["recent_emails"]:
        print(f"- {email['subject']}")
```

## 🛡️ 安全性

- ✅ 使用 SSL 加密连接
- ✅ 支持环境变量配置，避免硬编码密码
- ✅ 授权码机制，不暴露真实密码
- ✅ 本地运行，数据不上传任何第三方服务器

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

1. Fork 本项目
2. 创建你的特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开 Pull Request

## 📄 许可证

本项目采用 [MIT](LICENSE) 许可证开源。

## 💖 支持

如果这个项目对你有帮助，请给它一颗 ⭐️ Star！

[![Star History Chart](https://api.star-history.com/svg?repos=wangruixue2018/qq-email-checker&type=Date)](https://star-history.com/#wangruixue2018/qq-email-checker&Date)

## 📮 联系方式

- GitHub: [@wangruixue2018](https://github.com/wangruixue2018)
- Email: 1428581091@qq.com

---

<p align="center">Made with ❤️ by wangruixue2018</p>
