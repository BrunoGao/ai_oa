#!/usr/bin/env python3
"""
测试报告邮件发送脚本
功能: 读取测试报告，生成 HTML 邮件并发送
"""

import os
import json
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Optional


class TestReportEmailer:
    """测试报告邮件发送器"""

    def __init__(self):
        self.smtp_host = os.getenv("SMTP_HOST", "smtp.example.com")
        self.smtp_port = int(os.getenv("SMTP_PORT", "587"))
        self.smtp_user = os.getenv("SMTP_USER", "")
        self.smtp_password = os.getenv("SMTP_PASSWORD", "")
        self.from_email = os.getenv("FROM_EMAIL", self.smtp_user)
        self.to_emails = os.getenv("TO_EMAILS", "").split(",")

        # 项目信息
        self.project_name = os.getenv("PROJECT_NAME", "FastAPI Template")
        self.branch = os.getenv("BRANCH", "main")
        self.commit = os.getenv("COMMIT", "unknown")
        self.author = os.getenv("AUTHOR", "unknown")
        self.build_url = os.getenv("BUILD_URL", "#")

    def load_test_summary(self, report_dir: str) -> Optional[Dict[str, Any]]:
        """加载测试摘要"""
        summary_file = Path(report_dir) / "test-summary.json"

        if not summary_file.exists():
            print(f"测试摘要文件不存在: {summary_file}")
            return None

        with open(summary_file, "r") as f:
            return json.load(f)

    def load_coverage_summary(self, report_dir: str) -> Optional[Dict[str, Any]]:
        """加载覆盖率摘要"""
        coverage_file = Path(report_dir) / "coverage.json"

        if not coverage_file.exists():
            print(f"覆盖率文件不存在: {coverage_file}")
            return None

        with open(coverage_file, "r") as f:
            data = json.load(f)
            return data.get("totals", {})

    def generate_email_html(
        self, test_summary: Dict[str, Any], coverage_summary: Optional[Dict[str, Any]]
    ) -> str:
        """生成邮件 HTML 内容"""

        # 测试结果
        summary = test_summary.get("summary", {})
        total = summary.get("total", 0)
        passed = summary.get("passed", 0)
        failed = summary.get("failed", 0)
        skipped = summary.get("skipped", 0)

        # 判断状态
        status = "✅ 成功" if failed == 0 else "❌ 失败"
        status_color = "#22c55e" if failed == 0 else "#ef4444"

        # 覆盖率
        coverage_percent = "N/A"
        if coverage_summary:
            coverage_percent = f"{coverage_summary.get('percent_covered', 0):.1f}%"

        # 失败的测试
        failed_tests_html = ""
        if failed > 0:
            tests = test_summary.get("tests", [])
            failed_tests = [t for t in tests if t.get("outcome") == "failed"]

            failed_tests_html = """
            <h3 style="color: #ef4444; margin-top: 30px;">失败的测试</h3>
            <table style="width: 100%; border-collapse: collapse; margin-top: 10px;">
                <thead>
                    <tr style="background-color: #f3f4f6;">
                        <th style="padding: 10px; text-align: left; border: 1px solid #e5e7eb;">测试名称</th>
                        <th style="padding: 10px; text-align: left; border: 1px solid #e5e7eb;">错误信息</th>
                    </tr>
                </thead>
                <tbody>
            """

            for test in failed_tests[:10]:  # 最多显示 10 个
                test_name = test.get("nodeid", "Unknown")
                error_msg = test.get("call", {}).get("longrepr", "No error message")
                # 截取错误信息前200个字符
                error_msg = error_msg[:200] + "..." if len(error_msg) > 200 else error_msg

                failed_tests_html += f"""
                <tr>
                    <td style="padding: 10px; border: 1px solid #e5e7eb; font-family: monospace; font-size: 12px;">{test_name}</td>
                    <td style="padding: 10px; border: 1px solid #e5e7eb; font-family: monospace; font-size: 12px;">{error_msg}</td>
                </tr>
                """

            failed_tests_html += """
                </tbody>
            </table>
            """

        # 生成 HTML
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <style>
                body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; }}
                .container {{ max-width: 800px; margin: 0 auto; padding: 20px; }}
                .header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 30px; border-radius: 8px; }}
                .status {{ font-size: 24px; font-weight: bold; }}
                .info-card {{ background: #f9fafb; padding: 20px; border-radius: 8px; margin: 20px 0; }}
                .metrics {{ display: flex; justify-content: space-around; margin: 20px 0; }}
                .metric {{ text-align: center; }}
                .metric-value {{ font-size: 36px; font-weight: bold; }}
                .metric-label {{ color: #6b7280; margin-top: 5px; }}
                .footer {{ text-align: center; color: #6b7280; margin-top: 40px; font-size: 14px; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>{self.project_name}</h1>
                    <div class="status" style="color: {status_color};">{status}</div>
                    <p style="margin-top: 10px;">构建时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
                </div>

                <div class="info-card">
                    <h3>构建信息</h3>
                    <table style="width: 100%; border-collapse: collapse;">
                        <tr>
                            <td style="padding: 8px; font-weight: bold; width: 120px;">分支:</td>
                            <td style="padding: 8px;">{self.branch}</td>
                        </tr>
                        <tr>
                            <td style="padding: 8px; font-weight: bold;">Commit:</td>
                            <td style="padding: 8px; font-family: monospace;">{self.commit}</td>
                        </tr>
                        <tr>
                            <td style="padding: 8px; font-weight: bold;">作者:</td>
                            <td style="padding: 8px;">{self.author}</td>
                        </tr>
                    </table>
                </div>

                <h2 style="margin-top: 30px;">测试结果</h2>
                <div class="metrics">
                    <div class="metric">
                        <div class="metric-value" style="color: #22c55e;">✅ {passed}</div>
                        <div class="metric-label">通过</div>
                    </div>
                    <div class="metric">
                        <div class="metric-value" style="color: #ef4444;">❌ {failed}</div>
                        <div class="metric-label">失败</div>
                    </div>
                    <div class="metric">
                        <div class="metric-value" style="color: #f59e0b;">⏭️ {skipped}</div>
                        <div class="metric-label">跳过</div>
                    </div>
                    <div class="metric">
                        <div class="metric-value" style="color: #3b82f6;">📊 {total}</div>
                        <div class="metric-label">总计</div>
                    </div>
                </div>

                <div class="info-card">
                    <h3>代码覆盖率</h3>
                    <p style="font-size: 48px; font-weight: bold; text-align: center; margin: 20px 0; color: #667eea;">
                        {coverage_percent}
                    </p>
                </div>

                {failed_tests_html}

                <div class="info-card" style="margin-top: 30px;">
                    <h3>详细报告</h3>
                    <p>
                        <a href="{self.build_url}" style="color: #667eea; text-decoration: none; font-weight: bold;">
                            📋 查看完整构建日志
                        </a>
                    </p>
                    <p style="margin-top: 10px; color: #6b7280; font-size: 14px;">
                        下载 Artifacts 查看完整的测试报告和覆盖率报告
                    </p>
                </div>

                <div class="footer">
                    <p>此邮件由 CI/CD 系统自动发送</p>
                    <p>{self.project_name} © 2025</p>
                </div>
            </div>
        </body>
        </html>
        """

        return html

    def send_email(
        self, subject: str, html_content: str, attachments: list = None
    ) -> bool:
        """发送邮件"""

        if not self.smtp_user or not self.smtp_password:
            print("SMTP 用户名或密码未配置")
            return False

        if not self.to_emails or self.to_emails == [""]:
            print("收件人邮箱未配置")
            return False

        try:
            # 创建邮件
            msg = MIMEMultipart("alternative")
            msg["Subject"] = subject
            msg["From"] = self.from_email
            msg["To"] = ", ".join(self.to_emails)

            # 添加 HTML 内容
            html_part = MIMEText(html_content, "html", "utf-8")
            msg.attach(html_part)

            # 添加附件
            if attachments:
                for file_path in attachments:
                    if os.path.exists(file_path):
                        with open(file_path, "rb") as f:
                            part = MIMEBase("application", "octet-stream")
                            part.set_payload(f.read())
                            encoders.encode_base64(part)
                            part.add_header(
                                "Content-Disposition",
                                f"attachment; filename= {os.path.basename(file_path)}",
                            )
                            msg.attach(part)

            # 发送邮件
            print(f"连接到 SMTP 服务器: {self.smtp_host}:{self.smtp_port}")
            server = smtplib.SMTP(self.smtp_host, self.smtp_port)
            server.starttls()
            server.login(self.smtp_user, self.smtp_password)
            server.send_message(msg)
            server.quit()

            print(f"✅ 邮件发送成功: {', '.join(self.to_emails)}")
            return True

        except Exception as e:
            print(f"❌ 邮件发送失败: {e}")
            return False

    def run(self, report_dir: str):
        """运行邮件发送"""

        print(f"📧 开始发送测试报告邮件...")
        print(f"报告目录: {report_dir}")

        # 加载测试摘要
        test_summary = self.load_test_summary(report_dir)
        if not test_summary:
            print("❌ 无法加载测试摘要")
            return False

        # 加载覆盖率摘要
        coverage_summary = self.load_coverage_summary(report_dir)

        # 生成邮件内容
        html_content = self.generate_email_html(test_summary, coverage_summary)

        # 确定邮件主题
        summary = test_summary.get("summary", {})
        failed = summary.get("failed", 0)
        status = "✅ Success" if failed == 0 else "❌ Failed"

        subject = f"[{self.project_name}] Build {status} - {self.branch} ({self.commit[:7]})"

        # 发送邮件
        return self.send_email(subject, html_content)


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("使用方法: python send-test-report-email.py <report_dir>")
        sys.exit(1)

    report_dir = sys.argv[1]
    emailer = TestReportEmailer()
    success = emailer.run(report_dir)

    sys.exit(0 if success else 1)
