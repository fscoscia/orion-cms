# Tasks

## 1. Preview side

- [x] 1.1 Escribir `data-block-id` en la envoltura de cada bloque solo en vista previa; prueba de que el sitio público no lo incluye
- [x] 1.2 En `preview.js`, resaltar al pasar y al hacer clic, y avisar al editor por `postMessage` solo cuando está dentro de otra ventana; volver a resaltar al recargar

## 2. Editor panel

- [x] 2.1 Confirmar cómo marca Wagtail 7.4 cada bloque en el formulario y el marco de vista previa, y anotarlo
  - Nota: comprobado en navegador con Wagtail 7.4.4: cada bloque lleva `data-contentpath="<id>"` y sus campos `…-N-value-<campo>`; el marco es `#w-preview-iframe` (durante la actualización hay un segundo marco), sin `sandbox`. La vista previa solo se actualiza con cambios hechos dos segundos después de cargar el editor, como en el formulario.
- [x] 2.2 Panel flotante con los cuatro campos y la acción de quitar, que lee y escribe el formulario y reutiliza el widget de color; registrarlo en el editor
- [x] 2.3 Mantenerlo abierto entre actualizaciones, cerrarlo si el bloque desaparece, con Escape y botón de cierre, y no abrirlo en pantallas angostas
- [x] 2.4 Textos traducibles y su traducción al español

## 3. Browser tests

- [x] 3.1 Pruebas de punta a punta: clic en un bloque abre el panel con sus valores; un cambio llega al formulario y a la vista previa; el borrador recibe los valores y la página publicada no cambia
- [x] 3.2 Pruebas: quitar, bloque eliminado, Escape, enlace dentro de un bloque, pantalla angosta, y la vista previa compartible sin panel

## 4. Docs and verification

- [x] 4.1 `estilos-y-diseno.md` y `CHANGELOG.md`
- [x] 4.2 `pipenv run test`, `test-postgres` y `test-mysql` una por una, pruebas de punta a punta, `lint`, `format`, `makemigrations --check`, `orion_check_conventions` y `openspec validate --strict`, anotando los resultados
  - Notas: por defecto 1141 pasan, 55 omitidas (endpoint pausado), 1 falla; PostgreSQL 1141, 55, 1; MySQL 1140, 56, 1. La única falla es `test_pipfile_pins_the_installed_version`, ya existente en HEAD. Pruebas de punta a punta (Playwright, PostgreSQL): 50 pasan, 11 son del panel. `orion_check_conventions`: 16 hallazgos, los mismos de antes. Lint, formato, `makemigrations --check` y `validate --strict` limpios. El panel se revisó en una captura del editor en español; no se probó en ceamso ni en Intervita.
