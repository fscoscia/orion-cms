# Tasks

## 1. Format of formatted fields in `schema`

- [x] 1.1 En `describe_block`, agregar a los bloques de texto enriquecido el campo `input` con lo que acepta, sus funciones y un ejemplo, y la nota del párrafo único para el título resaltado
- [x] 1.2 Pruebas: el título y el cuerpo del `hero` y de un bloque de texto describen su formato; cada ejemplo emitido valida contra su bloque; un bloque propio del proyecto también lo describe

## 2. Replacing a body

- [x] 2.1 Ampliar la descripción de `page_update_draft` para decir que el cuerpo enviado reemplaza al guardado y hay que reenviar todos los bloques
- [x] 2.2 Prueba: la descripción de la herramienta lo menciona y un cuerpo con un bloque menos deja la página con ese bloque menos

## 3. Omitted optional text

- [x] 3.1 Comprobar en el admin que el editor guarda `""` para un texto opcional en blanco (supuesto del diseño) y anotar el resultado en las notas de la tarea
  - Nota: comprobado a nivel de bloque, simulando el envío del formulario del editor (`value_from_datadict` con el campo en blanco): guarda `anchor: ''`; omitido por la API daba `None`. No se hizo con clics en el admin.
- [x] 3.2 En la limpieza del cuerpo, agregar `""` a los hijos de texto opcionales ausentes de un `StructBlock`, sin tocar los demás tipos ni los valores presentes
- [x] 3.3 Pruebas: `anchor` omitido queda `""`, `anchor` explícito se conserva, una imagen omitida sigue nula, y crear y editar dan el mismo resultado

## 4. AGENTS.md and guide

- [x] 4.1 Agregar al `AGENTS.md` de la plantilla el resumen del flujo del MCP (unas diez líneas) manteniendo el enlace a la guía; `CLAUDE.md` sin cambios
- [x] 4.2 Prueba de plantilla: el `AGENTS.md` generado contiene el resumen y `CLAUDE.md` sigue remitiendo a él
- [x] 4.3 Actualizar `docs/guias/usar-el-mcp.md` con el reemplazo del cuerpo, los formatos y cómo copiar el resumen a un proyecto ya generado; entrada en `CHANGELOG.md`

## 5. Verification

- [x] 5.1 `pipenv run test`, `test-postgres` y `test-mysql`, `pipenv run lint`, `makemigrations --check` y `openspec validate --strict`, anotando los resultados
  - Notas: SQLite/por defecto 1065 pasan, 55 omitidas (endpoint pausado), 1 falla; PostgreSQL 1065 pasan, 55 omitidas, 1 falla; MySQL 1064 pasan, 56 omitidas, 1 falla. La falla es `test_pipfile_pins_the_installed_version` (el `Pipfile` de la plantilla ya no trae `ref = "v..."`); falla igual en HEAD sin estos cambios, no es de este cambio. Lint, `makemigrations --check` y `validate --strict` limpios.
- [x] 5.2 Repetir la prueba de Intervita con un asistente nuevo (crear y editar un borrador) y comprobar que ya no necesita probar formatos
  - Nota: asistente nuevo, 1 intento por llamada, sin errores. Creó la página 21 (borrador), quitó un bloque reenviando el cuerpo y `page_get` mostró `anchor: ""` en ambos bloques. Le faltó saber el formato exacto de `fields` y del cuerpo (lista de `{type, value}`); queda como mejora aparte.
