# Tarea 1 — Exploracion del Repositorio

## Objetivo

Aprender a usar Claude Code para explorar y entender un repositorio de codigo.

## Instrucciones

1. Abre Claude Code en este repositorio:
   ```bash
   claude
   ```

2. Pidele a Claude que explore el proyecto:
   ```
   > Explora este repositorio y dame un resumen de su estructura,
     que hace cada archivo y que problemas ves.
   ```

3. Observa como Claude:
   - Lee multiples archivos automaticamente
   - Identifica la estructura del proyecto
   - Detecta patrones y problemas

4. Haz preguntas de seguimiento:
   ```
   > Que bugs encontraste en calculator.py?
   > Que le falta a la API de TODOs?
   > Como mejorarias las utilidades?
   ```

## Que aprenderas

- **Planning**: Claude planifica que archivos leer primero
- **Tools**: Usa herramientas de lectura y busqueda
- **Memory**: Mantiene contexto entre preguntas
- **Loop**: Investiga iterativamente hasta entender todo

## Criterio de exito

Claude deberia identificar:
- [ ] Al menos 4 bugs en `calculator.py`
- [ ] Los endpoints faltantes en `todo_api.py`
- [ ] La estructura general del proyecto
