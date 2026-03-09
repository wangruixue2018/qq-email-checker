#!/usr/bin/env python3
"""
QQ邮箱数据查询工具
使用IMAP协议访问QQ邮箱

功能：
- 查看收件箱邮件总数
- 查看未读邮件数量
- 获取最近邮件列表
- 查看邮箱文件夹

使用方法：
    export QQ_EMAIL="你的QQ邮箱"
    export QQ_AUTH_CODE="你的QQ邮箱授权码"
    python3 check_qq_email.py
"""

import imaplib
import email
import os
import sys
from email.header import decode_header


def decode_str(s):
    """解码邮件头"""
    if s is None:
        return ""
    value, charset = decode_header(s)[0]
    if isinstance(value, bytes):
        if charset:
            value = value.decode(charset)
        else:
            value = value.decode('utf-8', errors='ignore')
    return value


def get_email_content(msg, max_length=200):
    """获取邮件正文预览"""
    content = ""
    if msg.is_multipart():
        for part in msg.walk():
            content_type = part.get_content_type()
            if content_type == "text/plain":
                try:
                    content = part.get_payload(decode=True).decode('utf-8', errors='ignore')
                except:
                    try:
                        content = part.get_payload(decode=True).decode('gbk', errors='ignore')
                    except:
                        content = ""
                break
    else:
        try:
            content = msg.get_payload(decode=True).decode('utf-8', errors='ignore')
        except:
            try:
                content = msg.get_payload(decode=True).decode('gbk', errors='ignore')
            except:
                content = ""
    
    # 清理内容
    content = content.replace('\n', ' ').replace('\r', ' ').strip()
    if len(content) > max_length:
        content = content[:max_length] + "..."
    return content


def check_qq_email(email_address=None, password=None, show_count=5):
    """
    检查QQ邮箱
    
    Args:
        email_address: QQ邮箱地址，默认从环境变量 QQ_EMAIL 获取
        password: 授权码，默认从环境变量 QQ_AUTH_CODE 获取
        show_count: 显示最近多少封邮件，默认5封
    
    Returns:
        dict: 包含邮箱统计信息和邮件列表的字典
    """
    # 从环境变量获取配置
    email_address = email_address or os.environ.get('QQ_EMAIL')
    password = password or os.environ.get('QQ_AUTH_CODE')
    
    if not email_address or not password:
        print("❌ 错误: 请设置环境变量 QQ_EMAIL 和 QQ_AUTH_CODE")
        print("\n示例:")
        print('  export QQ_EMAIL="1428581091@qq.com"')
        print('  export QQ_AUTH_CODE="your_auth_code"')
        return None
    
    # QQ邮箱IMAP服务器设置
    imap_server = "imap.qq.com"
    imap_port = 993
    
    result = {
        "success": False,
        "email": email_address,
        "total": 0,
        "unread": 0,
        "recent_emails": [],
        "folders": [],
        "error": None
    }
    
    try:
        print(f"🔌 正在连接 QQ 邮箱服务器...")
        
        # 连接到IMAP服务器
        mail = imaplib.IMAP4_SSL(imap_server, imap_port)
        
        # 登录
        print(f"🔐 正在登录邮箱: {email_address}")
        mail.login(email_address, password)
        
        print("✅ 登录成功！\n")
        
        # 获取邮箱统计信息
        status, messages = mail.select('INBOX')
        total_messages = int(messages[0])
        result["total"] = total_messages
        print(f"📧 收件箱邮件总数: {total_messages}")
        
        # 搜索未读邮件
        status, unseen = mail.search(None, 'UNSEEN')
        unseen_count = len(unseen[0].split()) if unseen[0] else 0
        result["unread"] = unseen_count
        print(f"📬 未读邮件数: {unseen_count}")
        
        # 获取最近的邮件
        print(f"\n📨 最近 {show_count} 封邮件:")
        print("-" * 70)
        
        if total_messages > 0:
            start = max(1, total_messages - show_count + 1)
            for i in range(total_messages, start - 1, -1):
                try:
                    status, msg_data = mail.fetch(str(i), '(RFC822)')
                    if status == 'OK':
                        msg = email.message_from_bytes(msg_data[0][1])
                        
                        subject = decode_str(msg.get('Subject', '')) or "(无主题)"
                        from_addr = decode_str(msg.get('From', ''))
                        date = decode_str(msg.get('Date', ''))
                        
                        email_info = {
                            "index": total_messages - i + 1,
                            "subject": subject,
                            "from": from_addr,
                            "date": date,
                            "preview": get_email_content(msg)
                        }
                        result["recent_emails"].append(email_info)
                        
                        print(f"\n[{email_info['index']}] 📩 {subject}")
                        print(f"    👤 {from_addr}")
                        print(f"    📅 {date}")
                        if email_info['preview']:
                            print(f"    📝 {email_info['preview']}")
                        
                except Exception as e:
                    print(f"    ⚠️ 读取邮件失败: {e}")
        
        print("\n" + "-" * 70)
        
        # 列出所有文件夹
        print("\n📁 邮箱文件夹:")
        status, folders = mail.list()
        if status == 'OK':
            for folder in folders:
                folder_name = folder.decode('utf-8', errors='ignore')
                result["folders"].append(folder_name)
                # 提取文件夹名称
                if '"/' in folder_name:
                    name = folder_name.split('"/')[-1].strip('"')
                    print(f"  📂 {name}")
        
        # 关闭连接
        mail.close()
        mail.logout()
        
        result["success"] = True
        print("\n✅ 查询完成")
        return result
        
    except imaplib.IMAP4.error as e:
        error_msg = str(e)
        result["error"] = error_msg
        print(f"\n❌ IMAP错误: {error_msg}")
        print("\n💡 提示: QQ邮箱需要使用授权码而不是登录密码")
        print("获取授权码方法:")
        print("1. 登录QQ邮箱网页版 (https://mail.qq.com)")
        print("2. 设置 → 账户 → 开启IMAP/SMTP服务")
        print("3. 生成授权码")
        return result
    except Exception as e:
        result["error"] = str(e)
        print(f"\n❌ 错误: {e}")
        return result


def main():
    """主函数"""
    import argparse
    
    parser = argparse.ArgumentParser(description='QQ邮箱查询工具')
    parser.add_argument('-e', '--email', help='QQ邮箱地址')
    parser.add_argument('-p', '--password', help='QQ邮箱授权码')
    parser.add_argument('-n', '--count', type=int, default=5, help='显示最近邮件数量 (默认: 5)')
    
    args = parser.parse_args()
    
    check_qq_email(
        email_address=args.email,
        password=args.password,
        show_count=args.count
    )


if __name__ == "__main__":
    main()
