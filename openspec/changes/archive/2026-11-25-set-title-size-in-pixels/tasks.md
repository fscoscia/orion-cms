# Tasks

## 1. Field

- [x] 1.1 Reemplazar la lista `title_size` por un bloque numérico opcional (16 a 120) que convierta al leer `small`, `medium` y `large` en 24, 36 y 52
- [x] 1.2 Pruebas: rango y valores no numéricos rechazados; contenido guardado con las opciones anteriores se lee, se valida y se guarda como número

## 2. Rendering

- [x] 2.1 Escribir `data-title-size` y `--block-title-size` (en `rem`) en la envoltura solo con un entero válido
- [x] 2.2 Cambiar la regla de `orion.css` a la variable con el tope para pantallas angostas y recompilar
- [x] 2.3 Pruebas de punta a punta: un tamaño escrito se ve en escritorio y crece con el tamaño de letra grande; en 375 px se reduce sin desplazamiento horizontal; uno chico se respeta; gana a un CSS de proyecto

## 3. Migrations and docs

- [x] 3.1 Generar las migraciones de definición de Orion (`orion_pages`, `demo`) y comprobar que no tocan datos
  - Nota: `orion_pages` 0012 y `demo` 0010; `sqlmigrate` las muestra vacías (solo estado).
- [x] 3.2 Actualizar `estilos-y-diseno.md`, `CHANGELOG.md` y las traducciones
- [x] 3.3 `pipenv run test`, `test-postgres` y `test-mysql` una por una, pruebas de punta a punta, `lint`, `format`, `makemigrations --check` y `openspec validate --strict`, anotando los resultados
  - Notas: por defecto 1140 pasan, 55 omitidas (endpoint pausado), 1 falla; PostgreSQL 1140, 55, 1; MySQL 1139, 56, 1. La única falla es `test_pipfile_pins_the_installed_version`, ya existente en HEAD. Pruebas de punta a punta (Playwright, PostgreSQL): 39 pasan, 8 son de apariencia por bloque. `orion_check_conventions`: 16 hallazgos, los mismos de antes. Lint, formato, `makemigrations --check` y `validate --strict` limpios. No se probó en ceamso ni en Intervita.
