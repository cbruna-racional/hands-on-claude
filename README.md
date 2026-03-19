# Hands-On: Agentic Workflows con Claude Code

Workshop practico para aprender a usar **Claude Code** como agente autonomo que planifica, ejecuta y verifica tareas de software.

## Que es un Agentic Workflow?

A diferencia de un chatbot tradicional (una respuesta por turno, sin acciones reales), un **Agentic Workflow** puede:

- **Planificar** multiples pasos antes de ejecutar
- **Usar herramientas reales** (bash, APIs, archivos, GitHub)
- **Mantener memoria** de contexto extendida
- **Iterar autonomamente** hasta completar la tarea

## Componentes de un Agente IA

| Componente | Descripcion |
|------------|-------------|
| **Planning** | Divide la tarea en pasos accionables antes de ejecutar |
| **Tools** | Bash, APIs, web, archivos — los brazos del agente |
| **Memory** | Contexto, historial, RAG — el agente recuerda |
| **Loop** | Observa -> actua -> evalua. Repite hasta terminar |

## Prerequisitos

- [Claude Code CLI](https://docs.anthropic.com/en/docs/claude-code) instalado
- Python 3.8+
- GitHub CLI (`gh`) autenticado

```bash
pip install -r requirements.txt
```

## Quick Start

```bash
# 1. Clona el repo
git clone git@github.com:cbruna-racional/hands-on-claude.git
cd hands-on-claude

# 2. Instala dependencias
pip install -r requirements.txt

# 3. Corre los tests (algunos fallan a proposito!)
pytest tests/ -v

# 4. Abre Claude Code y empieza la tarea 1
claude
```

## Tareas del Workshop

| # | Tarea | Que practicas |
|---|-------|--------------|
| 1 | [Exploracion del repo](tasks/01-exploracion.md) | Planning + Tools |
| 2 | [Encontrar y corregir bugs](tasks/02-fix-bugs.md) | Loop autonomo |
| 3 | [Agregar nueva feature](tasks/03-nueva-feature.md) | Generacion de codigo |
| 4 | [Code review con GitHub](tasks/04-code-review.md) | Integracion externa |

## Estructura del proyecto

```
hands-on-claude/
├── src/
│   ├── calculator.py      # Calculadora con bugs intencionales
│   ├── todo_api.py        # API Flask incompleta
│   └── utils.py           # Funciones utilitarias
├── tests/
│   ├── test_calculator.py # 3 tests fallan por bugs
│   └── test_utils.py      # 8 tests pasan
├── tasks/                 # Tareas del workshop en orden
├── CLAUDE.md              # Instrucciones para Claude Code
└── requirements.txt
```

## Estado de los tests

Al clonar el repo, **3 tests fallan** intencionalmente:
- `test_multiplicar` — usa `+` en vez de `*`
- `test_factorial` — `range(1, n)` deberia ser `range(1, n+1)`
- `test_fibonacci` — referencia `fib[i-3]` en vez de `fib[i-2]`

Tu mision: usar Claude Code para encontrarlos y corregirlos.

---

> *"El futuro es agentico. No automatizas una respuesta. Automatizas un proceso completo."*
