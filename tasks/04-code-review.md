# Tarea 4 — Code Review con GitHub

## Objetivo

Usar Claude Code + GitHub para hacer code review automatico, simulando un workflow real.

## Instrucciones

### Paso 1: Crear un branch con cambios

```bash
git checkout -b feature/mi-mejora
```

Haz algun cambio en el codigo (o pide a Claude que lo haga):
```
> Agrega una funcion de ordenamiento en utils.py y crea un branch con los cambios
```

### Paso 2: Crear un Pull Request

```
> Crea un Pull Request con los cambios del branch actual
```

Claude usara `gh pr create` para crear el PR automaticamente.

### Paso 3: Code Review automatico

En otra sesion de Claude (o en la misma), pide:
```
> Revisa el Pull Request mas reciente de este repo.
  Analiza el codigo, busca bugs, problemas de seguridad y estilo.
  Deja comentarios en el PR.
```

### Paso 4: Observar el flujo completo

Claude actuara como reviewer:
1. Obtiene el diff del PR
2. Analiza el codigo linea por linea
3. Busca: bugs, seguridad, estilo, rendimiento
4. Deja comentarios directamente en GitHub

## Referencia: Pseudocodigo del Agente

```
TOOLS: [github_cli]
LOOP:
  1. gh pr list
  2. gh pr diff <numero>
  3. analizar_codigo(diff)
     -> seguridad, estilo, bugs
  4. SI hay_issues:
       gh pr review --comment
  5. SI todo_ok:
       gh pr review --approve
```

## Que aprenderas

- Integracion de Claude con **GitHub**
- Flujo completo de **code review automatico**
- Como un agente puede **interactuar con servicios externos**

## Criterio de exito

- [ ] Se creo un branch con cambios
- [ ] Se abrio un PR en GitHub
- [ ] Claude reviso el PR y dejo feedback
