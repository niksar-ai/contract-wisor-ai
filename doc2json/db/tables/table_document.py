from sqlmodel import Field, SQLModel, LargeBinary
from uuid import UUID, uuid4


from doc2json.db.tables.base_class import StatusEnum, TimestampModel, UUIDModel


class DocumentBase(SQLModel):
    create_user: str = Field(nullable=True)
    update_user: str = Field(nullable=True)
    update_date: str = Field(nullable=True)
    update_time: str = Field(nullable=True)


class Document(DocumentBase, UUIDModel, table=True):
    document_file_type: str = Field(nullable=False)
    document_file_type: str = Field(nullable=False)
    document_type_id: UUID = Field(
        default_factory=uuid4,
        nullable=True
    )
    metadata_id: UUID = Field(
        default_factory=uuid4,
        nullable=True
    )
    
    name: str = Field(nullable=True)
    page_count: int = Field(nullable=True)
    size: int = Field(nullable=True)
    state: str = Field(nullable=True)
    status: str = Field(nullable=True)
    content: int = Field(nullable=True)
    text_content: int = Field(nullable=True)

    __tablename__ = "document"
