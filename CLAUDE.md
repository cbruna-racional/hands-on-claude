# CLAUDE.md — Instrucciones para Claude Code

## Contexto del proyecto

Este es un repositorio de workshop para aprender Agentic Workflows con Claude Code.
Contiene codigo Python con bugs intencionales y features incompletas para que los participantes practiquen.

## Reglas

- El codigo esta en Python 3.8+
- Usa `pytest` para correr tests: `pytest tests/`
- El estilo de codigo sigue PEP 8
- Los commits deben ser en espanol
- Cuando encuentres un bug, explica que hace mal antes de corregirlo

## Estructura

- `src/` — Codigo fuente con bugs intencionales
- `tests/` — Tests unitarios
- `tasks/` — Tareas del workshop en orden

## Comandos utiles

```bash
# Correr todos los tests
pytest tests/ -v

# Correr un test especifico
pytest tests/test_calculator.py -v

# Correr con cobertura
pytest tests/ --cov=src
```
