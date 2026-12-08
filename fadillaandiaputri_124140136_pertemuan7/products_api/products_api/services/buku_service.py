from sqlalchemy import select

from products_api.models.mymodel import Buku, KategoriBuku


def get_all_buku(db):
    return db.scalars(
        select(Buku).order_by(Buku.id)
    ).all()


def get_buku_by_id(db, buku_id):
    return db.get(Buku, buku_id)


def create_buku(db, data):
    kategori = db.get(KategoriBuku, data["kategori_id"])

    if kategori is None:
        raise ValueError("Kategori buku tidak ditemukan")

    buku = Buku(**data)
    db.add(buku)
    db.flush()
    return buku


def update_buku(db, buku, data):
    if "kategori_id" in data:
        kategori = db.get(KategoriBuku, data["kategori_id"])

        if kategori is None:
            raise ValueError("Kategori buku tidak ditemukan")

    for key, value in data.items():
        setattr(buku, key, value)

    db.flush()
    return buku


def delete_buku(db, buku):
    db.delete(buku)
    db.flush()
