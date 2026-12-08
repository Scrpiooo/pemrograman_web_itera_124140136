from pyramid.view import view_config
from pyramid.response import Response
from marshmallow import ValidationError
from sqlalchemy.exc import SQLAlchemyError
import json

from products_api.schemas.kategori_schema import KategoriBukuSchema
from products_api.services import kategori_service


schema = KategoriBukuSchema()
many_schema = KategoriBukuSchema(many=True)


def json_response(data, status=200):
    return Response(
        json.dumps(data),
        status=status,
        content_type="application/json",
        charset="utf-8"
    )


@view_config(route_name="kategori_list", request_method="GET")
def get_all(request):
    data = kategori_service.get_all_kategori(request.dbsession)
    return json_response(many_schema.dump(data))


@view_config(route_name="kategori_list", request_method="POST")
def create(request):
    try:
        data = schema.load(request.json_body)
        kategori = kategori_service.create_kategori(
            request.dbsession, data
        )
        return json_response(schema.dump(kategori), 201)

    except ValidationError as err:
        return json_response({"errors": err.messages}, 400)

    except SQLAlchemyError:
        request.tm.abort()
        return json_response({"error": "Gagal menyimpan kategori"}, 500)


@view_config(route_name="kategori_detail", request_method="GET")
def get_detail(request):
    kategori = kategori_service.get_kategori_by_id(
        request.dbsession, int(request.matchdict["id"])
    )

    if kategori is None:
        return json_response({"error": "Kategori tidak ditemukan"}, 404)

    return json_response(schema.dump(kategori))


@view_config(route_name="kategori_detail", request_method="PUT")
def update(request):
    try:
        kategori = kategori_service.get_kategori_by_id(
            request.dbsession, int(request.matchdict["id"])
        )

        if kategori is None:
            return json_response({"error": "Kategori tidak ditemukan"}, 404)

        data = schema.load(request.json_body, partial=True)
        kategori = kategori_service.update_kategori(
            request.dbsession, kategori, data
        )
        return json_response(schema.dump(kategori))

    except ValidationError as err:
        return json_response({"errors": err.messages}, 400)

    except SQLAlchemyError:
        request.tm.abort()
        return json_response({"error": "Gagal mengubah kategori"}, 500)


@view_config(route_name="kategori_detail", request_method="DELETE")
def delete(request):
    kategori = kategori_service.get_kategori_by_id(
        request.dbsession, int(request.matchdict["id"])
    )

    if kategori is None:
        return json_response({"error": "Kategori tidak ditemukan"}, 404)

    try:
        kategori_service.delete_kategori(request.dbsession, kategori)
        return json_response({"message": "Kategori berhasil dihapus"})

    except SQLAlchemyError:
        request.tm.abort()
        return json_response({"error": "Gagal menghapus kategori"}, 500)
