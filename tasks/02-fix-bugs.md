# Tarea 2 — Encontrar y Corregir Bugs

## Objetivo

Usar Claude Code como agente autonomo para encontrar bugs, corregirlos y verificar con tests.

## Instrucciones

1. Pide a Claude que corra los tests:
   ```
   > Corre los tests y dime cuales fallan
   ```

2. Pide que corrija los bugs:
   ```
   > Corrige todos los bugs en calculator.py y asegurate de que los tests pasen
   ```

3. Observa el **loop agentico**:
   - Claude lee el codigo
   - Identifica los bugs
   - Hace las correcciones
   - Corre los tests para verificar
   - Si algo falla, corrige y repite

## Bugs intencionales en `calculator.py`

| Funcion | Bug |
|---------|-----|
| `multiplicar()` | Usa `+` en vez de `*` |
| `dividir()` | No maneja division por cero |
| `factorial()` | `range(1, n)` deberia ser `range(1, n+1)` |
| `promedio()` | No maneja lista vacia |
| `fibonacci()` | Usa `fib[i-3]` en vez de `fib[i-2]` |

## Que aprenderas

- El **loop autonomo**: observa -> actua -> evalua -> repite
- Como Claude usa **bash** para correr tests
- Como **itera** hasta que todos los tests pasan

## Criterio de exito

- [ ] Todos los tests en `test_calculator.py` pasan
- [ ] El codigo corregido es limpio y legible
- [ ] Claude explico cada bug antes de corregirlo
