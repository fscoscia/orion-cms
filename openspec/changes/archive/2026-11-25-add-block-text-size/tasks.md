# Tasks

## 1. Field and rendering

- [x] 1.1 Agregar `text_size` (entero opcional, 12 a 32) a `BaseContentBlock` y a su área de ajustes, y escribir `data-text-size` y `--block-text-size` en la envoltura solo con un valor válido
- [x] 1.2 Regla en `orion.css` para el texto de lectura, clase `orion-figure` en la cifra de estadísticas y recompilar
- [x] 1.3 Pruebas: rango, envoltura, bloque sin valor sin cambios

## 2. Preview panel

- [x] 2.1 Sumar el campo al panel y su etiqueta traducible; la acción de quitar lo vacía
- [x] 2.2 Pruebas de punta a punta: cambiar el tamaño desde el panel; párrafos y listas cambian y títulos, antetítulo, botón y cifras no; gana a un CSS de proyecto; sigue el tamaño de letra del sitio

## 3. Migrations, docs and verification

- [x] 3.1 Migraciones de definición de Orion (`orion_pages`, `demo`) sin cambios de datos
- [x] 3.2 `estilos-y-diseno.md`, `crear-un-bloque.md`, `CHANGELOG.md` y traducciones
- [x] 3.3 `pipenv run test`, `test-postgres` y `test-mysql` una por una, pruebas de punta a punta, `lint`, `format`, `makemigrations --check`, `orion_check_conventions` y `openspec validate --strict`, anotando los resultados
  - Notas: por defecto 1156 pasan, 55 omitidas (endpoint pausado), 1 falla; PostgreSQL 1156, 55, 1; MySQL 1155, 56, 1. La única falla es `test_pipfile_pins_the_installed_version`, ya existente en HEAD. Pruebas de punta a punta (Playwright, PostgreSQL): 53 pasan. Migraciones `orion_pages` 0013 y `demo` 0011, solo estado. `orion_check_conventions`: 16 hallazgos, los mismos de antes. Lint, formato, `makemigrations --check` y `validate --strict` limpios. No se probó en ceamso ni en Intervita.
