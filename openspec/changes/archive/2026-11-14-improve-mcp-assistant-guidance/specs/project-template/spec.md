## ADDED Requirements

### Requirement: The generated AGENTS.md summarizes how to work through the MCP server
El `AGENTS.md` generado SHALL resumir en pocas líneas el flujo del servidor MCP, sin
sustituir la guía: consultar antes de escribir, pedir el esquema antes de crear una página,
enviar la revisión esperada al editar, reenviar el cuerpo completo, saber que todo queda como
borrador y que la cuenta técnica, al ser Editor, no cambia redirecciones ni datos del sitio.
El `CLAUDE.md` SHALL seguir remitiendo al `AGENTS.md`.

#### Scenario: The summary is in AGENTS.md
- **WHEN** se abre el `AGENTS.md` de un proyecto recién generado
- **THEN** contiene el resumen del flujo del MCP y enlaza la guía para el detalle

#### Scenario: CLAUDE.md is unchanged
- **WHEN** se abre el `CLAUDE.md` generado
- **THEN** remite al `AGENTS.md` y no repite el resumen
