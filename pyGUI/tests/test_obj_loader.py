from geometry_loader.obj_loader import OBJLoader


def test_load_cube():

    geometry = OBJLoader.load(
        "assets/objects/cube.obj"
    )

    assert geometry.get_vertex_count() == 8
    assert geometry.get_edge_count() == 12


def test_vertex_shape():

    geometry = OBJLoader.load(
        "assets/objects/cube.obj"
    )

    assert geometry.vertices.shape == (8, 3)


def test_edge_shape():

    geometry = OBJLoader.load(
        "assets/objects/cube.obj"
    )

    assert geometry.edges.shape == (12, 2)