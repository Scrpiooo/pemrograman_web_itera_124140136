from pyramid.view import view_config
from pyramid.response import Response
from marshmallow import ValidationError
from sqlalchemy.exc import SQLAlchemyError
import json

from products_api.schemas.buku_schema import BukuSchema
from products_api.services import buku_service


schema = BukuSchema()
many_schema = BukuSchema(many=True)


def json_response(data, status=200):
    return Response(
        json.dumps(data),
        status=status,
        content_type="application/json",
        charset="utf-8"
    )


@view_config(route_name="buku_list", request_method="GET")
def get_all(request):
    data = buku_service.get_all_buku(request.dbsession)
    return json_response(many_schema.dump(data))


@view_config(route_name="buku_list", request_method="POST")
def create(request):
    try:
        data = schema.load(request.json_body)
        buku = buku_service.create_buku(request.dbsession, data)
        result = schema.dump(buku)

        return json_response(result, 201)

    except ValidationError as err:
        return json_response({"errors": err.messages}, 400)

    except ValueError as err:
        return json_response({"error": str(err)}, 400)

    except SQLAlchemyError:
        return json_response({"error": "Gagal menyimpan buku"}, 500)


@view_config(route_name="buku_detail", request_method="GET")
def get_detail(request):
    buku = buku_service.get_buku_by_id(
        request.dbsession, int(request.matchdict["id"])
    )

    if buku is None:
        return json_response({"error": "Buku tidak ditemukan"}, 404)

    return json_response(schema.dump(buku))


@view_config(route_name="buku_detail", request_method="PUT")
def update(request):
    try:
        buku = buku_service.get_buku_by_id(
            request.dbsession, int(request.matchdict["id"])
        )

        if buku is None:
            return json_response({"error": "Buku tidak ditemukan"}, 404)

        data = schema.load(request.json_body, partial=True)
        buku = buku_service.update_buku(
            request.dbsession, buku, data
        )

        result = schema.dump(buku)

        return json_response(result)

    except ValidationError as err:
        return json_response({"errors": err.messages}, 400)

    except ValueError as err:
        return json_response({"error": str(err)}, 400)

    except SQLAlchemyError:
        request.tm.abort()
        return json_response({"error": "Gagal mengubah buku"}, 500)


@view_config(route_name="buku_detail", request_method="DELETE")
def delete(request):
    buku = buku_service.get_buku_by_id(
        request.dbsession, int(request.matchdict["id"])
    )

    if buku is None:
        return json_response({"error": "Buku tidak ditemukan"}, 404)

    try:
        buku_service.delete_buku(request.dbsession, buku)

        return json_response({"message": "Buku berhasil dihapus"})

    except SQLAlchemyError:
        request.tm.abort()
        return json_response({"error": "Gagal menghapus buku"}, 500)
