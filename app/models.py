<<<<<<< HEAD
from sqlalchemy.orm import Mapped, mapped_column
import secrets
=======
import secrets
from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import String, Text, ForeignKey, DateTime
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.ext.mutable import MutableList
from datetime import datetime
>>>>>>> rewrite-2

from .extensions import db
from .utils import utcnow


class User(db.Model):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(16), unique=True)
    password: Mapped[str] = mapped_column()

    def __init__(self, username, password):
        self.username = username
        self.password = password


<<<<<<< HEAD
class Conversation(db.Model):
    __tablename__ = "conversations"

    id: Mapped[int] = mapped_column(db.Integer, primary_key=True)
    public_id = db.Column(
        db.Text,
        unique=True,
        index=True,
        nullable=False,
        default=lambda: secrets.token_urlsafe(6),  # 8 characters
    )
    user_id: Mapped[int] = mapped_column(
        db.Integer, db.ForeignKey("users.id"), nullable=False, index=True
    )
    created_at = db.Column(db.DateTime(timezone=True), nullable=False, default=utcnow)
    ended_at = db.Column(db.DateTime(timezone=True))

    def __init__(self, user_id):
        self.user_id = user_id


class Message(db.Model):
    __tablename__ = "messages"

    id = db.Column(db.Integer, primary_key=True)
    conversation_id: Mapped[int] = mapped_column(
        db.Integer, db.ForeignKey("conversations.id"), nullable=False, index=True
=======
class Message(db.Model):
    __tablename__ = "messages"

    id: Mapped[int] = mapped_column(primary_key=True)
    conversation_id: Mapped[int] = mapped_column(
        ForeignKey("conversations.id"), index=True
    )
    role: Mapped[str] = mapped_column(Text)  # 'teacher' or 'student'
    content: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow
>>>>>>> rewrite-2
    )

    def __init__(self, conversation_id: int, role: str, content: str):
        self.conversation_id = conversation_id
        self.role = role
        self.content = content


class Conversation(db.Model):
    __tablename__ = "conversations"

    id: Mapped[int] = mapped_column(primary_key=True)
    public_id: Mapped[str] = mapped_column(
        Text,
        unique=True,
        index=True,
        default=lambda: secrets.token_urlsafe(6),  # 8 characters
    )
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow
    )
    ended_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    def __init__(self, user_id: int):
        self.user_id = user_id

class KnowledgeGraph(db.Model):
    __tablename__ = "knowledge_graphs"

    id: Mapped[int] = mapped_column(primary_key=True)
    conversation_id: Mapped[int] = mapped_column(
        ForeignKey("conversations.id"), unique=True
    )
    elements: Mapped[list[dict[str, str]]] = mapped_column(
        MutableList.as_mutable(JSONB), default=list
    )
    last_message_id: Mapped[int] = mapped_column(default=0)

    def __init__(self, conversation_id: int):
        self.conversation_id = conversation_id
        self.elements = []
        self.last_message_id = 0
