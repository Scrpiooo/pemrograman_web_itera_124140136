def includeme(config):
    config.add_static_view('static', 'static', cache_max_age=3600)

    # Halaman utama
    config.add_route('home', '/')

    # Endpoint kategori buku
    config.add_route('kategori_list', '/api/kategori-buku')
    config.add_route('kategori_detail', '/api/kategori-buku/{id}')

    # Endpoint buku
    config.add_route('buku_list', '/api/buku')
    config.add_route('buku_detail', '/api/buku/{id}')
