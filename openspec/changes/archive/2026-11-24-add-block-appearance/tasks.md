# Tasks

## 1. Fields

- [x] 1.1 Crear `ColorBlock` (hexadecimal opcional, selector nativo y borrar) y agregar `background_color`, `text_color`, `title_size` y `spacing` a `BaseContentBlock` y a su área de ajustes
- [x] 1.2 Pruebas: los campos aparecen en los ajustes; color inválido falla; un cuerpo guardado sin los campos sigue siendo válido y se renderiza igual

## 2. Rendering

- [x] 2.1 Aplicar las variables y los atributos de datos en la envoltura del bloque solo cuando hay valor; elegir blanco o casi negro cuando hay fondo y no texto
- [x] 2.2 Reglas en `orion.css` (fuera de `@layer`) para fondo, texto, tamaño del título y espacio vertical, y recompilar el CSS
- [x] 2.3 Revisar cada bloque de Orion con un fondo, un título grande y cada espacio; anotar los que pintan fondo propio y tratarlos o documentarlos
  - Nota: revisados los 21 bloques con `.orion-block`. La portada y las cifras pintan su sección y se vuelve transparente (probado en un navegador real). La llamada a la acción y la cuenta regresiva pintan una tarjeta interior con texto blanco fijo: el fondo elegido se ve alrededor y la tarjeta conserva el suyo (documentado). La prueba en navegador reveló que el texto enriquecido (`prose`) ignoraba el color; se agregaron sus variables.
- [x] 2.4 Pruebas: sin valores el HTML es idéntico al anterior; con valores la envoltura lleva lo esperado; el nivel de encabezado no cambia; el CSS compilado está al día

## 3. Migrations and compatibility

- [x] 3.1 Generar las migraciones de definición en las apps de Orion con cuerpos y comprobar que no tocan datos
  - Nota: migraciones `orion_pages` 0011 y `demo` 0009; `sqlmigrate` las muestra como no-op (solo estado).
- [x] 3.2 Prueba con contenido guardado antes del cambio (cuerpo sin los campos) en las tres bases de datos

## 4. Docs and verification

- [x] 4.1 Actualizar `docs/guias/estilos-y-diseno.md` y `crear-un-bloque.md` (cómo respeta un bloque propio la apariencia), `CHANGELOG.md` con el aviso de la migración, y las traducciones
  - Nota: traducciones al español en `core`; guías `estilos-y-diseno.md` y `crear-un-bloque.md` y `CHANGELOG.md` con el aviso de migración.
- [x] 4.2 Prueba de punta a punta con Playwright: elegir un fondo y un título grande en un bloque y verlos en el sitio
- [x] 4.3 Pruebas en PostgreSQL y MySQL (una por una), `lint`, `format`, `makemigrations --check`, `orion_check_conventions` y `openspec validate --strict`, anotando los resultados
  - Notas: por defecto 1123 pasan, 55 omitidas (endpoint pausado), 1 falla; PostgreSQL 1123, 55, 1; MySQL 1122, 56, 1. La única falla es `test_pipfile_pins_the_installed_version`, ya existente en HEAD. Pruebas de punta a punta (Playwright, PostgreSQL): 33 pasan, 2 son de este cambio. `orion_check_conventions`: 16 hallazgos, los mismos de antes. Lint, formato, `makemigrations --check` y `validate --strict` limpios. No se probó aún en Intervita.
