def test_create_kategori(testapp):
    response = testapp.post_json(
        '/api/kategori-buku',
        {
            'nama_kategori': 'Fiksi',
            'deskripsi': 'Novel dan cerita'
        }
    )

    assert response.status_code == 201
    assert response.json['nama_kategori'] == 'Fiksi'


def test_buku_validation_error(testapp):
    response = testapp.post_json(
        '/api/buku',
        {
            'judul': 'Laskar Pelangi'
        },
        status=400
    )

    assert 'pengarang' in response.json['errors']
    assert 'penerbit' in response.json['errors']