# Tasks

## 1. Precedence

- [x] 1.1 Poner `!important` a las reglas de apariencia por bloque y aplicar el color de texto a los textos del bloque; recompilar `orion.css`
- [x] 1.2 Comprobar la regla contra el CSS real de un proyecto (ceamso) en un navegador
  - Nota: inyectada en la página de ceamso, el título pasó de 32px blanco a 36px y al color elegido.
- [x] 1.3 Prueba de punta a punta con un CSS de proyecto más específico: gana el editor; un bloque sin valores conserva el del proyecto
  - Nota: la prueba falla con el CSS anterior y pasa con el nuevo.

- [x] 1.4 Que el color de texto elegido no alcance a los botones (restaurar el color de texto del sitio en `.orion-buttons`) y probarlo con un CSS de proyecto que usa `var(--color-ink)` en el botón
  - Nota: reportado en ceamso; comprobado en su página real.

## 2. Docs and verification

- [x] 2.1 Corregir `estilos-y-diseno.md` y `CHANGELOG.md`
- [x] 2.2 `pipenv run test`, `test-postgres` y `test-mysql` una por una, pruebas de punta a punta, `lint`, `format`, `makemigrations --check` y `openspec validate --strict`, anotando los resultados
  - Notas: por defecto 1123 pasan, 55 omitidas (endpoint pausado), 1 falla; PostgreSQL 1123, 55, 1; MySQL 1122, 56, 1. La única falla es `test_pipfile_pins_the_installed_version`, ya existente en HEAD. Pruebas de punta a punta (Playwright, PostgreSQL): 36 pasan, 5 son de apariencia por bloque. Con el CSS anterior, dos de ellas fallan (la de precedencia y la del botón) y con el nuevo pasan. Lint, formato, `makemigrations --check` y `validate --strict` limpios.
