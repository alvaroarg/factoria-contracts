# Codex Cloud · Jira → Draft PR

Estado del proveedor en este repositorio de contratos — pendiente de piloto en la nube.

| Papel en Claude | Papel en Codex | Modelo | Configuración |
|---|---|---|---|
| Opus orquestador | Sesión principal | `gpt-6.3-astra` | [Prompt completo](01-scheduled-implement.md) y selector de modelo de la tarea |
| Sonnet builder | Un agente por story | `gpt-6.2-sol` | [feature-builder.toml](.codex/agents/feature-builder.toml) |
| Opus reviewer | Un agente nuevo por revisión | `gpt-6.3-astra` | [pr-reviewer.toml](.codex/agents/pr-reviewer.toml) |

## Instalación por repositorio

1. Conserva el [routing compartido](../jira/ROUTING.md) con `agent-ready` y solo `engine-openai`. Mantén las ramas `codex/<KEY>` y el marcador `Factory Engine: openai`.
2. Copia los dos archivos de `multiprovider/openai/.codex/agents/` a `.codex/agents/` de la rama de confianza del producto. Conserva su AGENTS.md. Al migrar, sustituye el prompt de la tarea existente y retira las copias anteriores de la factoría en `automation/openai/` cuando dejen de usarse. El orquestador nuevo es autónomo.
3. En [Codex Cloud](https://learn.chatgpt.com/docs/cloud) elige **Work in → Cloud** y publica un entorno para el repo. Comprueba las dependencias, los comandos del producto, la carga de los dos perfiles, la ejecución paralela y el espacio para tres worktrees. El contrato usa la rama predeterminada del remoto. Para fijar otra, indica `BASE_BRANCH=master` o la rama correspondiente.
4. Conecta Jira (detalle, enlaces, sprints, comentarios y transiciones) y GitHub (leer PR, diffs y checks, publicar ramas de trabajo y crear Draft PR). Excluye merge y despliegue. Mantén las credenciales fuera del prompt.
5. En una tarea nueva selecciona **GPT-6.3 Astra**. Pega el [contrato completo](01-scheduled-implement.md) y añade este bloque con el repo y proyecto reales.

```text
REPO=OWNER/REPO
PROJECT=PB
MODE=inspect
```

La inspección consume cuota. Comprueba que devuelve dos sesiones distintas con los modelos correctos, el mismo SHA y la selección sin escrituras. Para el piloto usa `MODE=build` con `ISSUE=PB-123` sustituida por una clave aprobada. En PB se exige el sprint activo del tablero 6 y el estado Tareas por hacer. Jira permanece En curso durante la revisión y pasa a CODE REVIEW tras el PASS y los checks. Para KAN indica `PROJECT=KAN` y usa su flujo Listo → In Progress → AI Review → Human Review.

Tras el piloto, quita `ISSUE` y configura una única [tarea diaria](https://learn.chatgpt.com/docs/automations?surface=app) por repo con el mismo entorno. Prueba primero `MODE=inspect` con el equipo apagado. Solo activa `MODE=build` si la ejecución alojada conserva el entorno, el modelo y los agentes verificados.

La disponibilidad de tareas web por sí sola no acredita que puedan ejecutar este entorno de desarrollo. Si falta alguna capacidad, deja el horario desactivado y registra `CONFIG_BLOCKED`. El prompt no cambia el modelo de la sesión. La duración del entorno puede acortar la espera de dependencias.

Los [subagentes](https://learn.chatgpt.com/docs/agent-configuration/subagents) heredan permisos de la sesión. El reviewer tiene prohibido escribir por contrato. El TOML por sí solo no garantiza aislamiento del shell ni de los conectores. Usa credenciales de lectura para el reviewer cuando el entorno lo permita y audita las llamadas. Los worktrees separan ramas, pero comparten máquina.

## Matriz de piloto

| Caso | Evidencia esperada |
|---|---|
| Modelo, agente, integración o contexto independiente ausente | CONFIG_BLOCKED antes de cambiar Jira, sin sustitución |
| Etiqueta ausente, doble o de otro proveedor | SKIP incluso si la etiqueta cambia justo antes de reclamar la story |
| Padre de otro motor con PR abierto verificado | Rama desde su SHA y Draft PR contra la rama padre. Padre humano pendiente o ramas divergentes mantienen la story sin reclamar |
| Cuatro stories elegibles | Tres builders Sol en paralelo por Rank, tres rutas y ramas distintas, checkout padre limpio. La cuarta sigue sin reclamar |
| Draft PR y revisión | Marcadores `Factory Engine: openai` y `Factory Jira: <KEY>`. Astra nuevo lee el diff publicado, sin escrituras. Un SHA cambiado invalida el PASS |
| Correcciones | Mismo Sol y worktree para código. Solo Astra principal edita AGENTS.md existente. PASS en revisión 4 permite la revisión humana, otro rechazo bloquea |
| Fin de lote | Pruebas y estado verificables por story. Sin merge ni transición a Done |
