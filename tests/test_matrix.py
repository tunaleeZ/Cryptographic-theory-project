from core.matrix_operations import determinant_mod, invert_matrix_mod


def test_matrix_inverse_mod_26():
    mat = [[1, 2], [5, 1]]
    inv = invert_matrix_mod(mat, 26)
    assert inv == [[23, 6], [15, 23]]


def test_matrix_invalid_det():
    mat = [[2, 0], [0, 1]]
    try:
        invert_matrix_mod(mat, 26)
        assert False, "matrix should be rejected"
    except ValueError:
        pass
