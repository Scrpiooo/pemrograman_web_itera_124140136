
from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .meta import Base


class KategoriBuku(Base):
    __tablename__ = "kategori_buku"

    id: Mapped[int] = mapped_column(primary_key=True)
    nama_kategori: Mapped[str] = mapped_column(String(100), nullable=False)
    deskripsi: Mapped[str | None] = mapped_column(Text, nullable=True)

    buku: Mapped[list["Buku"]] = relationship(
        back_populates="kategori",
        cascade="all, delete-orphan"
    )


class Buku(Base):
    __tablename__ = "buku"

    id: Mapped[int] = mapped_column(primary_key=True)
    judul: Mapped[str] = mapped_column(String(200), nullable=False)
    pengarang: Mapped[str] = mapped_column(String(150), nullable=False)
    penerbit: Mapped[str] = mapped_column(String(150), nullable=False)
    tahun_terbit: Mapped[int] = mapped_column(nullable=False)

    kategori_id: Mapped[int] = mapped_column(
        ForeignKey("kategori_buku.id"),
        nullable=False
    )

    kategori: Mapped["KategoriBuku"] = relationship(
        back_populates="buku"
    )
