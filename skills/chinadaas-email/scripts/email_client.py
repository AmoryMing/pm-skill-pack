#!/usr/bin/env python3
"""<YOUR_COMPANY>企业邮箱客户端 -- 腾讯企业邮箱 SMTP/IMAP"""
import argparse, smtplib, imaplib, email, json, os, sys
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders, policy
from email.header import decode_header
from datetime import datetime, timedelta
import yaml

CONFIG_PATH = os.path.join(os.path.dirname(__file__), '..', 'config.yaml')

def load_config():
    with open(CONFIG_PATH, 'r') as f:
        return yaml.safe_load(f)

def send_email(to, subject, body, cc=None, html=False, attachments=None):
    """发送邮件"""
    cfg = load_config()
    msg = MIMEMultipart()
    msg['From'] = cfg['email']
    msg['To'] = to if isinstance(to, str) else ', '.join(to)
    if cc:
        msg['Cc'] = cc if isinstance(cc, str) else ', '.join(cc)
    msg['Subject'] = subject

    content_type = 'html' if html else 'plain'
    msg.attach(MIMEText(body, content_type, 'utf-8'))

    if attachments:
        for filepath in attachments:
            if os.path.exists(filepath):
                part = MIMEBase('application', 'octet-stream')
                with open(filepath, 'rb') as f:
                    part.set_payload(f.read())
                encoders.encode_base64(part)
                part.add_header('Content-Disposition', f'attachment; filename="{os.path.basename(filepath)}"')
                msg.attach(part)

    all_recipients = [to] if isinstance(to, str) else list(to)
    if cc:
        all_recipients += [cc] if isinstance(cc, str) else list(cc)

    with smtplib.SMTP_SSL(cfg['smtp_server'], cfg['smtp_port']) as server:
        server.login(cfg['email'], cfg['password'])
        server.sendmail(cfg['email'], all_recipients, msg.as_string())

    print(json.dumps({"status": "sent", "to": msg['To'], "cc": msg.get('Cc', ''), "subject": subject}, ensure_ascii=False))

def inbox(limit=20, unread_only=False):
    """查看收件箱"""
    cfg = load_config()
    with imaplib.IMAP4_SSL(cfg['imap_server'], cfg['imap_port']) as mail:
        mail.login(cfg['email'], cfg['password'])
        mail.select('INBOX')
        criteria = 'UNSEEN' if unread_only else 'ALL'
        _, msg_ids = mail.search(None, criteria)
        ids = msg_ids[0].split()
        recent = ids[-limit:] if len(ids) > limit else ids
        results = []
        for mid in reversed(recent):
            _, data = mail.fetch(mid, '(BODY.PEEK[HEADER.FIELDS (FROM SUBJECT DATE)])')
            raw = data[0][1]
            msg = email.message_from_bytes(raw, policy=policy.default)
            subj = str(msg['Subject'] or '(无主题)')
            frm = str(msg['From'] or '')
            dt = str(msg['Date'] or '')
            results.append({"id": mid.decode(), "from": frm, "subject": subj, "date": dt})
        print(json.dumps(results, ensure_ascii=False, indent=2))

def read_email(msg_id):
    """读取邮件正文"""
    cfg = load_config()
    with imaplib.IMAP4_SSL(cfg['imap_server'], cfg['imap_port']) as mail:
        mail.login(cfg['email'], cfg['password'])
        mail.select('INBOX')
        _, data = mail.fetch(str(msg_id).encode(), '(RFC822)')
        msg = email.message_from_bytes(data[0][1], policy=policy.default)
        body = msg.get_body(preferencelist=('plain', 'html'))
        content = body.get_content() if body else '(空)'
        attachments = [part.get_filename() for part in msg.iter_attachments()] if msg.is_multipart() else []
        print(json.dumps({
            "from": str(msg['From']),
            "to": str(msg['To']),
            "subject": str(msg['Subject']),
            "date": str(msg['Date']),
            "body": content[:3000],
            "attachments": attachments
        }, ensure_ascii=False, indent=2))

def search_email(from_addr=None, subject=None, since=None):
    """搜索邮件"""
    cfg = load_config()
    with imaplib.IMAP4_SSL(cfg['imap_server'], cfg['imap_port']) as mail:
        mail.login(cfg['email'], cfg['password'])
        mail.select('INBOX')
        criteria = []
        if from_addr:
            criteria.append(f'FROM "{from_addr}"')
        if subject:
            criteria.append(f'SUBJECT "{subject}"')
        if since:
            criteria.append(f'SINCE {since}')
        search_str = ' '.join(criteria) if criteria else 'ALL'
        _, msg_ids = mail.search(None, search_str)
        ids = msg_ids[0].split()
        print(json.dumps({"count": len(ids), "ids": [i.decode() for i in ids[-20:]]}, ensure_ascii=False))

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='<YOUR_COMPANY>企业邮箱客户端')
    sub = parser.add_subparsers(dest='cmd')

    p_send = sub.add_parser('send')
    p_send.add_argument('--to', required=True, help='收件人（多人用逗号分隔）')
    p_send.add_argument('--subject', '-s', required=True)
    p_send.add_argument('--body', '-b', required=True)
    p_send.add_argument('--cc', help='抄送')
    p_send.add_argument('--html', action='store_true')
    p_send.add_argument('--attach', nargs='*', help='附件路径')

    p_inbox = sub.add_parser('inbox')
    p_inbox.add_argument('--limit', '-n', type=int, default=20)
    p_inbox.add_argument('--unread', action='store_true')

    p_read = sub.add_parser('read')
    p_read.add_argument('--id', required=True)

    p_search = sub.add_parser('search')
    p_search.add_argument('--from', dest='from_addr')
    p_search.add_argument('--subject')
    p_search.add_argument('--since', help='YYYY-MM-DD')

    args = parser.parse_args()
    if args.cmd == 'send':
        to_list = [t.strip() for t in args.to.split(',')]
        send_email(to_list if len(to_list) > 1 else to_list[0], args.subject, args.body,
                   cc=args.cc, html=args.html, attachments=args.attach)
    elif args.cmd == 'inbox':
        inbox(args.limit, args.unread)
    elif args.cmd == 'read':
        read_email(args.id)
    elif args.cmd == 'search':
        search_email(args.from_addr, args.subject, args.since)
    else:
        parser.print_help()
