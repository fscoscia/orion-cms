# Tasks

## 1. Tool descriptions

- [x] 1.1 Definir `PAGE_FIELDS` y usarlo en `page_create_draft` y `page_update_draft`, con la forma de `fields` (título y slug dentro) y la del cuerpo con un ejemplo
- [x] 1.2 Pruebas: ambas herramientas describen `fields` igual y mencionan el título y el cuerpo; las herramientas de ajustes conservan su descripción

## 2. Schema

- [x] 2.1 En `schema`, agregar `input` (forma y ejemplo con el primer bloque del cuerpo) a cada campo de cuerpo
- [x] 2.2 Pruebas: el cuerpo de `orion_pages.contentpage` trae su forma y un ejemplo con un bloque que existe y valida; la respuesta sigue por debajo del límite de tamaño

## 3. Docs and verification

- [x] 3.1 Nota en `docs/guias/usar-el-mcp.md` y entrada en `CHANGELOG.md`
- [x] 3.2 `pipenv run test`, `test-postgres` y `test-mysql` una por una, `lint`, `makemigrations --check` y `openspec validate --strict`, anotando los resultados (la falla ya conocida de `test_pipfile_pins_the_installed_version` se anota aparte)
  - Notas: por defecto 1069 pasan, 55 omitidas (endpoint pausado), 1 falla; PostgreSQL 1069, 55, 1; MySQL 1068, 56, 1. La única falla es `test_pipfile_pins_the_installed_version`, ya existente en HEAD y ajena a este cambio. Lint, formato, `makemigrations --check` y `validate --strict` limpios.
