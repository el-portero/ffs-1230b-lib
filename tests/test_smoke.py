import slugkit


def test_package_imports_and_has_version():
    assert isinstance(slugkit.__version__, str)
    assert slugkit.__version__
