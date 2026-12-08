from marshmallow import Schema, fields, validate

class KategoriBukuSchema(Schema):
    id = fields.Int(dump_only=True)

    nama_kategori = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=100)
    )

    deskripsi = fields.Str(
        allow_none=True,
        load_default=None
    )
