# Tarea 3 — Agregar una Nueva Feature

## Objetivo

Usar Claude Code para implementar funcionalidad nueva en la API de TODOs.

## Instrucciones

1. Pide a Claude que implemente los endpoints faltantes:
   ```
   > Implementa los endpoints que faltan en todo_api.py:
     - PUT /todos/<id> para actualizar
     - DELETE /todos/<id> para eliminar
     - GET /todos?completado=true para filtrar
     - GET /todos/stats para estadisticas
   ```

2. Pide que agregue tests:
   ```
   > Crea tests para los nuevos endpoints en tests/test_todo_api.py
   ```

3. Pide que verifique:
   ```
   > Corre todos los tests y asegurate de que pasen
   ```

## Endpoints esperados

### PUT /todos/<id>
- Actualiza titulo, completado, o prioridad
- Retorna 404 si no existe
- Retorna el TODO actualizado

### DELETE /todos/<id>
- Elimina un TODO por ID
- Retorna 404 si no existe
- Retorna mensaje de confirmacion

### GET /todos?completado=true
- Filtra TODOs por estado
- Soporta `?prioridad=alta`

### GET /todos/stats
- Retorna estadisticas:
  ```json
  {
    "total": 5,
    "completados": 2,
    "pendientes": 3,
    "por_prioridad": {"alta": 1, "media": 3, "baja": 1}
  }
  ```

## Que aprenderas

- Claude como **generador de codigo** completo
- Planificacion de features multiples
- Generacion automatica de tests
- Iteracion hasta que todo funciona

## Criterio de exito

- [ ] Los 4 endpoints estan implementados
- [ ] Hay tests para cada endpoint
- [ ] Todos los tests pasan
