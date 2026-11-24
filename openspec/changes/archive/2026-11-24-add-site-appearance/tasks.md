# Tasks

## 1. App and model

- [x] 1.1 Crear la app `orion.appearance` con `AppearanceSettings` (colores, combinación de tipografía, tamaño de letra y esquinas, todos opcionales), su migración y su alta en los ajustes de Wagtail
- [x] 1.2 Validar los colores (hexadecimal de seis dígitos) y las opciones; permiso solo para Administradores y superusuarios
- [x] 1.3 Pruebas: guardar vacío, color inválido, valor con `}` o `</style>`, Editor sin acceso

## 2. Applying the appearance

- [x] 2.1 Derivar la escala de tonos del color principal y los dos del acento (reutilizando `orion.editor.colors`) y comprobar qué tonos usan los templates
  - Nota: los templates usan sobre todo `primary-700` (botones), `50`, `100`, `200` y `900`; el color elegido es el 600 y el 700 sale más oscuro, así que el aviso de contraste (texto blanco sobre el 600) es conservador.
- [x] 2.2 Etiqueta `appearance_style` en `base.html`, después de `extra_css`, que emite un solo `<style>` con nonce y nada si no hay valores
- [x] 2.3 Tamaño de letra y esquinas: confirmar que el CSS compilado lee `--radius-*` y el tamaño en `html`, y recompilar `orion.css` si hace falta
  - Nota: el CSS compilado lee `--radius-lg` y `--radius-2xl` y los tamaños de texto son `rem`, así que ambos controles funcionan; las variables de radio se redefinen en toda la escala.
- [x] 2.4 Pruebas: sin valores no hay etiqueta; con valores salen las variables esperadas; gana al CSS del proyecto; el CSS compilado está al día

## 3. Fonts

- [x] 3.1 Incluir las fuentes variables woff2 (Figtree, Young Serif, Atkinson Hyperlegible Next, las de otros proyectos del equipo) con sus licencias y sus `@font-face` con `font-display: swap`, y precargar solo la combinación elegida
- [x] 3.2 Pruebas: ninguna petición de fuentes externas, el precargado corresponde a la combinación y el presupuesto de Lighthouse sigue cumpliéndose en las páginas de ejemplo
  - Nota: comprobado que no hay peticiones a servicios de fuentes externos y que el precargado corresponde a la combinación. **No se corrió Lighthouse**: el repositorio no tiene ese script; queda por medir en un sitio real.

## 4. Admin experience

- [x] 4.1 Selector de color en el formulario y aviso de contraste que no bloquea
- [x] 4.2 Botón "Restablecer" con CSRF y registro de quién y cuándo (confirmar si el registro de Wagtail admite ajustes)
  - Nota: el registro usa `wagtail.log_actions.log` con una acción propia registrada; la prueba comprueba la entrada con su autor.
- [x] 4.3 Vaciar la caché de páginas al guardar y al restablecer (agregar el modelo a `INVALIDATING_MODELS`)
- [x] 4.4 Pruebas: restablecer deja el ajuste vacío y registra la acción; guardar vacía la caché; pruebas de punta a punta con Playwright de elegir un color y verlo en el sitio

## 5. Docs and verification

- [x] 5.1 Sección nueva en `docs/guias/estilos-y-diseno.md` (qué cambia el panel, la precedencia sobre el CSS del proyecto), `CHANGELOG.md` y traducciones al español
- [x] 5.2 Pruebas en PostgreSQL y MySQL (una por una), `lint`, `format`, `makemigrations --check`, `orion_check_conventions` y `openspec validate --strict`, anotando los resultados
  - Notas: por defecto 1106 pasan, 55 omitidas (endpoint pausado), 1 falla; PostgreSQL 1106, 55, 1; MySQL 1105, 56, 1. La falla es `test_pipfile_pins_the_installed_version`, ya existente en HEAD. Pruebas de punta a punta (Playwright, PostgreSQL): 31 pasan, 3 son de este cambio. El presupuesto de consultas subió 1 por página sin caché (lectura del ajuste) y el test de CSS compilado reconoce la plantilla del admin. `orion_check_conventions`: 16 hallazgos, los mismos que sin este cambio. Lint, formato y `makemigrations --check` limpios.
