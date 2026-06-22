"""Pruebas para el módulo principal."""

from ia_tests.main import main


def test_main_prints_hello(capsys):
    """Verifica que main imprima 'hola mundo'."""
    main()
    captured = capsys.readouterr()
    assert captured.out.strip() == "hola mundo"
