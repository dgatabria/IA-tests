# IA Tests

Proyecto de prueba en Python.

## Instalación

```bash
python -m pip install -e .
```

## Uso

```bash
python -m ia_tests
# o
python -m src/ia_tests
```

## Tests

```bash
python -m pytest tests/ -v
```

## Estructura del proyecto

```
IA-tests/
├── pyproject.toml
├── README.md
├── .gitignore
├── LICENSE
├── src/
│   └── ia_tests/
│       ├── __init__.py
│       ├── __main__.py
│       └── main.py
└── tests/
    ├── __init__.py
    └── test_main.py
```

## Licencia

MIT
