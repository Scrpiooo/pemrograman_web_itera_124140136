from sqlalchemy import select

from products_api.models.mymodel import KategoriBuku

def get_all_kategori(db):
    return db.scalars(
        select(KategoriBuku).order_by(KategoriBuku.id)
    ).all()


def get_kategori_by_id(db, kategori_id):
    return db.get(KategoriBuku, kategori_id)


def create_kategori(db, data):
    kategori = KategoriBuku(**data)
    db.add(kategori)
    db.flush()
    return kategori


def update_kategori(db, kategori, data):
    for key, value in data.items():
        setattr(kategori, key, value)

    db.flush()
    return kategori


def delete_kategori(db, kategori):
    db.delete(kategori)
    db.flush()
