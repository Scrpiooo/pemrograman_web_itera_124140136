from marshmallow import Schema, fields, validate

class BukuSchema(Schema):
    id = fields.Int(dump_only=True)

    judul = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=200)
    )

    pengarang = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=150)
    )

    penerbit = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=150)
    )

    tahun_terbit = fields.Int(
        required=True,
        validate=validate.Range(min=1, max=2100)
    )

    kategori_id = fields.Int(
        required=True,
        validate=validate.Range(min=1)
    )
