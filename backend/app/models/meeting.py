"""
Meeting model - 示例业务模块
会议纪要模型 - 展示如何使用 TenantBaseModel
"""
from typing import Optional
from sqlalchemy import String, BigInteger, Text, Integer
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import TenantBaseModel


class Meeting(TenantBaseModel):
    """
    Meeting model - 会议纪要

    继承自 TenantBaseModel，自动包含：
    - 审计字段 (create_user, create_time, update_user, update_time)
    - 软删除 (is_deleted)
    - 多租户隔离 (org_id)

    Usage:
        # 创建会议
        meeting = Meeting(
            title="产品需求评审会议",
            description="讨论 Q1 产品路线图",
            status="pending",
            org_id=current_user.org_id,
            create_user=current_user.username,
            create_user_id=current_user.id,
        )
        db.add(meeting)
    """

    __tablename__ = "meeting"

    title: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
        comment="会议标题"
    )

    description: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
        comment="会议描述"
    )

    # 会议录音文件路径（用于 ASR 转写）
    audio_file_path: Mapped[Optional[str]] = mapped_column(
        String(500),
        nullable=True,
        comment="录音文件路径"
    )

    # ASR 转写结果
    transcription: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
        comment="语音转文字结果"
    )

    # LLM 生成的会议纪要
    summary: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
        comment="LLM 生成的会议摘要"
    )

    # 会议参与者
    participants: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
        comment="参会人员（JSON 数组字符串）"
    )

    # 会议状态
    status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default="pending",
        comment="状态 (pending/processing/completed/failed)"
    )

    # 会议时长（秒）
    duration: Mapped[Optional[int]] = mapped_column(
        Integer,
        nullable=True,
        comment="会议时长（秒）"
    )

    def __repr__(self) -> str:
        return f"<Meeting(id={self.id}, title={self.title}, org_id={self.org_id})>"
