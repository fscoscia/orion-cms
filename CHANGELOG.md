# Changelog

Todos los cambios relevantes de Orion se registran en este archivo. El formato sigue
[Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y las versiones siguen
[Semantic Versioning](https://semver.org/lang/es/).

## [Unreleased]

### Added

- Tamaño del texto por bloque (12 a 32 px), en el engranaje y en el panel de la vista previa:
  párrafos, citas, pies de foto y listas del texto con formato; no títulos, botones ni cifras
  grandes. Al actualizar, cada proyecto con cuerpos propios corre `makemigrations` y `migrate`
  (migración de estado).
- Panel de apariencia en la vista previa del editor: un clic en un bloque lo resalta y abre un
  panel flotante con su fondo, color de texto, tamaño del título y espacio, que escribe en el
  formulario de la página. No publica ni guarda por una vía propia, y no aparece en la vista
  previa compartible, en otra pestaña, en pantallas angostas ni en el sitio.
- El "Tamaño del título" de un bloque pasa de la lista chico, mediano y grande a un número en
  píxeles. Los valores guardados antes se leen como 24, 36 y 52 px, sin migrar datos. Al
  actualizar, cada proyecto con cuerpos propios corre `makemigrations` y `migrate` (migración
  de estado).
- Apariencia por bloque: todo bloque de contenido ofrece, en su engranaje, color de fondo, color
  del texto, tamaño del título (en píxeles, de 16 a 120; sigue el tamaño de letra del sitio y se
  achica solo en celulares) y espacio vertical, con selector de color. Se aplican a la
  envoltura del bloque y, con un fondo sin color de texto, el texto se elige solo para que se
  lea. Un bloque sin valores se ve igual que antes. **Al actualizar:** la definición de los
  bloques cambia, así que cada proyecto con cuerpos propios corre `makemigrations` y `migrate`
  (migración de estado, sin cambios de datos). Lo que el editor elige para un bloque gana al CSS del
  proyecto y a los textos que fijan su color. La llamada a la acción y la cuenta regresiva
  conservan el fondo de su tarjeta.
- Ajuste "Apariencia" (app `orion.appearance`, solo para Administradores): color principal y de
  acento con selector libre y aviso de contraste, tres combinaciones de tipografía con fuentes
  propias (Figtree, Young Serif, Atkinson Hyperlegible), tamaño de letra y esquinas. Se aplica
  como variables CSS al final del `<head>` y gana al CSS del proyecto; "Restablecer" vuelve al
  diseño original y queda en el registro. Sin valores guardados no cambia nada. Migración nueva
  y aditiva: correr `migrate` al actualizar.
- Las herramientas MCP de página describen la forma de `fields` (el título y el slug van
  dentro; un cuerpo es una lista de bloques con `type` y `value`, con un ejemplo) y `schema`
  muestra la forma y un ejemplo del cuerpo de cada tipo de página.
- El servidor MCP guía mejor a un asistente sin contexto: `schema` indica en `input` qué
  formato acepta cada texto enriquecido (con un ejemplo), la descripción de
  `page_update_draft` avisa que el cuerpo se reemplaza entero, y el `AGENTS.md` de un proyecto
  nuevo resume el flujo del MCP. Un texto opcional omitido en un bloque se guarda vacío, como
  lo guarda el editor, en vez de nulo. Los proyectos ya generados copian el resumen a mano.
- Alcance de clave MCP `full` (solo lo crea un superusuario): además de leer y guardar
  borradores, cambia redirecciones y los datos y textos del sitio, con los permisos de su usuario.
  Cada escritura guarda los valores previos y `settings_revert` los restaura si nadie los cambió
  después; no deshace redirecciones creadas ni publica ni borra.
- Endpoint MCP dentro del sitio (`POST /_mcp/`, apagado por defecto con `ORION_MCP_ENDPOINT`) con
  claves de API que se crean y revocan en el admin: se guardan solo con hash, actúan como un
  usuario de Wagtail y tienen alcance de solo lectura o de lectura y borradores. Recibos de
  operación para reintentos seguros, límites de uso, un registro por llamada sin secretos y la
  guía `mcp-en-produccion`. Las herramientas del registro pasan a niveles de acceso.
- Escritura opt-in en el servidor MCP local (`orion_mcp --allow-writes`): crear y actualizar
  borradores de páginas, redirecciones y los datos y textos del sitio, siempre como la cuenta
  técnica `orion-agent` (se crea con `orion_create_agent_user`), con sus permisos, sin publicar
  ni borrar. Capa `orion.operations` con permisos, validación y revisiones, y `page_get`
  devuelve `latest_revision_id`.
- Servidor MCP local de solo lectura (`manage.py orion_mcp`, app `orion.mcp`) con herramientas
  para consultar el sitio: resumen, esquema de páginas y bloques, árbol de páginas, ajustes,
  redirecciones, 404, formularios (sin envíos), convenciones, imágenes sin uso y salud. Guía
  `usar-el-mcp`.
- Guía `identidad-y-seo`: favicon, imagen para redes, descripción, `robots.txt` y Search Console, con el
  reparto entre el admin y el asistente; la guía de arranque y el README usan `pipenv` con la
  carpeta temporal `orion-tools`; `estilos-y-diseno` cubre el sitio sin diseño y `trabajar-con-ia`
  los formularios.
- Paquete `orion` instalable desde GitHub, con extras `postgres` y `mysql`.
- Ajustes base configurables por variables de entorno, con validación al arrancar (clave
  secreta obligatoria fuera de debug, booleanos inválidos, ruta del admin) y valores
  seguros por defecto fuera de debug.
- Chequeo de sistema `orion.E001` para SSL y TLS de email activados a la vez.
- Endpoint de salud en `/health/`.
- Rutas base: admin en ruta configurable (`ORION_ADMIN_PATH`), documentos y páginas.
- Plantilla base `orion/base.html` y plantilla para páginas genéricas.
- Proyecto de ejemplo, pruebas en PostgreSQL y MySQL, Ruff, pre-commit y
  `docker-compose.yml` opcional.
- Multi-idioma: catálogo de idiomas en `LANGUAGES`, idiomas agregados desde el admin
  (wagtail-localize) y publicados desde **Configuración → Idiomas**; el idioma base siempre
  es público.
- URLs por idioma con el idioma base sin prefijo; redirecciones `302` para idiomas no
  públicos y páginas sin traducción publicada.
- Etiquetas de template `{% language_switcher %}` y `{% hreflang_links %}`, incluidas en
  `orion/base.html`.
- Traducción de páginas campo por campo y aviso de textos pendientes con wagtail-localize.
- Chequeos `orion.E002` (idioma base fuera del catálogo) y `orion.E003` (rutas por idioma
  ausentes en el archivo de rutas principal).
- Traducción al español de los textos de la app `orion.localization`.
- Datos fijos del sitio (logos, contacto y redes sociales) en **Propiedades → Datos del
  sitio** (`orion.site_data.SiteSettings`), iguales en todos los idiomas.
- Textos del sitio traducibles (eslogan y texto legal del pie), una versión por idioma
  (`SiteTexts`), con respaldo al idioma base y la etiqueta `{% get_site_texts %}`.
- Menús del encabezado y del pie, de dos niveles y traducibles (`orion.navigation.Menu`),
  con la etiqueta `{% site_menu %}`: oculta ítems a páginas no publicadas, marca el ítem
  actual con `aria-current` y usa el menú del idioma base si falta la traducción.
- `LinkBlock` en `orion.core.blocks`: enlace a página (en el idioma de la visita), URL
  externa, email o teléfono, con un solo destino y rechazo de URLs del propio sitio.
- Encabezado y pie en `orion/base.html` (`orion/includes/header.html` y `footer.html`,
  reemplazables), enlace para saltar al contenido y menú accesible en celular.
- CSS de Orion compilado con Tailwind 4 y versionado, con colores y fuentes como variables
  CSS; comandos `css-build` y `css-watch` (django-tailwind-cli, solo para desarrollo).
- Alpine.js 3.17.4 en su variante compatible con CSP y `orion/js/orion.js`.
- Permisos de textos del sitio y menús para los grupos *Editors* y *Moderators*.
- Traducción al español de los textos de `orion.core`, `orion.site_data` y
  `orion.navigation`.
- Biblioteca de bloques en `orion.core.blocks`: Hero, Texto, Imagen, Galería, Imagen y
  texto, Tarjetas, Cifras, Pestañas, Acordeón, Llamada a la acción, Logos, Datos de
  contacto y Botones, con descripción y vista previa en el editor, y `ContentStreamBlock`
  que los reúne como cuerpo de página.
- Interruptor "Visible" en cada bloque para ocultarlo sin borrarlo, y campo "Estilo" con
  opciones que declara cada proyecto en `ORION_BLOCK_STYLES` (sin migraciones).
- Títulos de bloque con palabras resaltadas en el color de acento (negrita).
- Texto enriquecido con el plugin de tipografía de Tailwind, ligado a las variables de
  color y fuente del tema.
- Imágenes de bloques en WebP con `srcset`, medidas y carga diferida, con texto alternativo
  obligatorio o marca de decorativa.
- Componentes `tabs` y `counter` de Alpine (compatibles con CSP) para las pestañas y las
  cifras animadas; el acordeón usa `<details>` nativo.
- App `demo` del proyecto de ejemplo con una página que usa todos los bloques.
- Tipos de página en `orion.pages`: Portada, Página libre, Página de contacto, Listado de
  artículos y Artículo, con reglas de dónde va cada uno.
- La primera migración reemplaza la página de bienvenida de Wagtail por una Portada, solo
  si sigue intacta.
- Artículos con fecha, resumen, imagen (texto alternativo o decorativa), categorías y
  etiquetas; listados paginados (`ORION_ARTICLES_PER_PAGE`) con filtros por categoría y
  etiqueta, y feed RSS por listado e idioma (`ORION_FEED_ITEMS`).
- Categorías (dos niveles) y etiquetas traducibles, con permisos para los grupos de
  editores y moderadores.
- Bloque "Últimas novedades" y validación de que el Hero sea el primer bloque.
- Mapas con Leaflet 1.9.4 y teselas de OpenStreetMap: ubicación del sitio en Datos del
  sitio (elegida con un clic, arrastrando o con coordenadas), mapa en la Página de
  contacto y bloque Mapa con varios puntos. Se cargan a pedido del visitante; proveedor
  de teselas configurable con `ORION_MAP_TILES`.
- Vista previa en el selector para todos los bloques: los que muestran imágenes o
  artículos usan imágenes y artículos de ejemplo de Orion
  (`orion/core/static/orion/samples/`, generadas con `scripts/make_sample_images.py`), sin
  agregar nada a la biblioteca ni a las páginas.
- Admin (`orion.editor`): panel de inicio con saludo, acciones según permisos y cambios
  sin publicar; atajos "Nuevo artículo" y "Ver el sitio"; Informes y Ayuda solo para
  administradores; accesos al encabezado y al pie desde la barra del sitio; logo y nombre
  del cliente en el admin y colores con `ORION_ADMIN_COLORS` (chequeos `orion.E004` y
  `orion.W001`).
- `WAGTAIL_ENABLE_UPDATE_CHECK = False`: el admin no consulta nuevas versiones de Wagtail.
- Vista previa del editor: abierta por defecto a media pantalla en pantallas anchas, en
  tamaño escritorio para las páginas de Orion, botón con su nombre, enlaces que no navegan
  dentro de ella y modo "Vista previa / Editar" en celular.
- Roles: los grupos de Wagtail pasan a "Editores" y "Administradores" (migración
  `orion_editor.0001_roles`, conserva usuarios y permisos); Administradores publica, borra
  y administra datos del sitio, idiomas y usuarios, sin acceso a sitios, colecciones,
  flujos ni grupos; el flujo de aprobación pasa a "Aprobación de administradores".
- Admin completo en español: catálogo con las frases que Wagtail y wagtail-localize no
  traducen (`LOCALE_PATHS`), etiquetas del login y columna de uso de las regiones; prueba
  y script para detectar frases nuevas sin traducir.
- Verificación en dos pasos obligatoria en el admin (django-otp y segno): alta con código
  QR en el primer ingreso, 10 códigos de respaldo de un solo uso, "Verificación en dos
  pasos" en el menú de la cuenta (regenerar códigos, otro teléfono) y "Restablecer 2FA"
  en la lista de usuarios para los administradores. `ORION_2FA_REQUIRED` lo apaga en
  desarrollo y `orion.W002` avisa si está apagado sin `DEBUG`.
- Calendario de publicaciones en el admin: publicaciones y bajas programadas del mes, de
  las páginas que cada usuario puede editar, con lista por día en el celular.
- Vista previa compartible: enlaces temporales (1, 7 o 30 días, revocables) en
  `/_preview/<código>/` que muestran el último borrador sin cuenta, sin indexarse ni
  guardarse en caché (migración `orion_editor.0002_previewlink`).
- Aviso a los administradores, en el panel y el calendario, cuando una publicación o baja
  programada lleva más de una hora de atraso (la tarea `publish_scheduled` no corre);
  el README documenta el cron.
- Imágenes en AVIF con WebP de respaldo (`<picture>`), con medidas con nombre
  (`orion.core.images`, `ORION_IMAGE_SIZES`) y la etiqueta `{% responsive_image %}`; la
  imagen del Hero y la del artículo se piden primero y el Hero inicial se precarga
  (`{% main_image_preload %}`).
- Biblioteca de imágenes: recortes generados en segundo plano al subir, originales
  reducidos a 2048 px, SVG aceptados y limpiados, límite de peso configurable
  (`ORION_IMAGE_MAX_UPLOAD_MB`), comandos `orion_generate_renditions` y
  `orion_unused_images`; los ajustes del sitio entran al índice de referencias (el uso
  de los logos se ve en el admin).
- SEO (`orion.seo`): título con el nombre del sitio, descripción con respaldos, canónica,
  Open Graph, Twitter Card, JSON-LD (sitio, organización, migas de pan, artículo),
  "No indexar" y "No seguir los enlaces" por página (`SeoMixin`), `/sitemap.xml` con los
  idiomas públicos, `/robots.txt` editable, favicon y verificación de Search Console en
  **Datos del sitio → SEO**, y descripción del sitio por idioma en **Textos del sitio**.
- Redirecciones de Wagtail para los Administradores (con importación CSV y creación
  automática al cambiar un slug) y monitor de URLs que dan 404 en **Informes**.
- Caché de página completa para visitas sin sesión (`orion.core.cache`), que se vacía
  sola al publicar o editar datos del sitio, con `ORION_PAGE_CACHE`,
  `ORION_PAGE_CACHE_MODELS` y el comando `orion_clear_page_cache`; menús calculados una
  vez por idioma; `ETag` y `Last-Modified` con respuestas 304.
- Caché configurable con `CACHE_URL` (archivos por defecto, Redis con `orion[redis]`,
  memoria), con claves propias de cada proyecto.
- Archivos estáticos con WhiteNoise: Brotli y gzip, nombres con hash e `immutable`.
- `ORION_FONT_PRELOAD` precarga las fuentes woff2 del proyecto.
- Pruebas con un presupuesto de consultas por tipo de página.
- Formularios (`orion.forms`): página Formulario con el constructor de Wagtail más
  teléfono y archivo adjunto (guardado en privado y descargable solo desde el admin),
  texto de agradecimiento o redirección, bloque Formulario, antispam siempre activo
  (CSRF, campo trampa, tiempo mínimo y límite por IP), consentimiento con enlace a la
  política de privacidad (**Datos del sitio**), límites de campos por proyecto, aviso por
  email con remitente, respuesta a quien envió y prueba desde el admin, y el comando
  `orion_create_example_forms`.
- Bandeja de envíos: estado (nuevo, leído, respondido) con filtro, búsqueda, detalle con
  notas internas, exportación CSV y Excel limpia, retención de 12 meses
  (`ORION_FORMS_RETENTION_MONTHS`, comando `orion_purge_submissions`) y borrado de los
  adjuntos al borrar envíos.
- Buscador del sitio (`orion.search`): índice del texto de los bloques, resúmenes e
  introducciones; configuración de idioma de PostgreSQL según el idioma base
  (`ORION_SEARCH_CONFIG`); búsqueda aproximada si `pg_trgm` está activo; página de
  resultados en `/buscar/` con filtro por tipo y paginación; formulario en el
  encabezado (`ORION_SEARCH_IN_HEADER`); resultados destacados para Editores y
  Administradores; informe de búsquedas frecuentes y sin resultados.
- Fragmentos de código desde el admin (`orion.snippets`): ubicación, activar y
  desactivar, alcance por páginas, tipos de página e idiomas, historial con
  restauración, permiso sin grupos (solo superusuarios por defecto), nunca en el admin ni
  en vistas previas, e interruptor de emergencia `ORION_SCRIPTS_DISABLED`.
- Pantalla **Integraciones** (`orion.integrations`) para administradores: estado del
  email (apagado, sin probar, activo o con errores), configuración sin la contraseña,
  último envío y último error, email de prueba, guía de activación con cPanel y
  proveedor de mapas. Registro de cada envío por SMTP y aviso en el panel de inicio
  cuando los emails no salen.
- Los envíos de formularios guardan si su aviso por email salió; el comando
  `orion_retry_form_emails` reenvía los pendientes de los últimos
  `ORION_FORMS_EMAIL_RETRY_DAYS` días (3 por defecto).
- Checklist de alta de cliente en `docs/alta-de-cliente.md`.
- Límite de intentos de login con django-axes: 5 contraseñas incorrectas bloquean al
  usuario desde esa IP por 15 minutos (`ORION_LOGIN_FAILURE_LIMIT`,
  `ORION_LOGIN_LOCKOUT_MINUTES`), con pantalla de bloqueo traducida y desbloqueo por
  comando; sin registro de cada ingreso.
- `ORION_TRUSTED_PROXIES`: la IP del visitante se lee de `X-Forwarded-For` detrás de
  proxies propios, para el límite de login y el de envíos de formularios.
- Recuperar la contraseña desde el login solo cuando hay servidor de email (o en
  desarrollo).
- Cambiar el email de una cuenta cierra sus otras sesiones, como ya pasaba con la
  contraseña.
- HTTPS forzado fuera de debug (salvo `/health/`) y HSTS de un año
  (`ORION_HSTS_SECONDS`); `X-Forwarded-Proto` solo con `ORION_TRUSTED_PROXIES`.
- Política de seguridad de contenido en el sitio público con un nonce nuevo por respuesta
  (también en la caché de página), `ORION_CSP` y `ORION_CSP_REPORT_ONLY`; los scripts de
  Orion, la barra de Wagtail y los fragmentos de código llevan el nonce.
- Documentos limitados por extensión (`ORION_DOCUMENT_EXTENSIONS`) y peso
  (`ORION_DOCUMENT_MAX_UPLOAD_MB`); documentos y adjuntos de formularios se validan por
  su contenido.
- Backups: `orion_backup` empaqueta la base de datos (`pg_dump`/`mysqldump`, según el
  motor), los medios y los adjuntos privados de formularios en un solo archivo;
  `orion_inspect_backup` muestra su manifiesto sin tocar nada; `orion_restore` lo
  restaura en otro servidor, con confirmación explícita (o `--noinput`) y rechazo si el
  motor del backup no coincide con el del servidor destino.
- `orion-start <nombre>`: comando de consola (envuelve `django-admin startproject`) que
  genera un proyecto cliente nuevo ya conectado a Orion (ajustes, rutas, WSGI, app
  `home`, `templates/`, `.env.example` y `Pipfile` con la versión instalada fijada).
  `manage.py orion_install`: deja ese proyecto funcionando (chequeo de la base, migración,
  superusuario administrador con `createsuperuser`, idioma base informado y formularios
  de ejemplo); correrlo de nuevo no duplica nada.
- Documentación: guías de deploy en VPS (Gunicorn, systemd, Nginx, Certbot) y en cPanel
  con Python (Setup Python App, `passenger_wsgi.py`, MySQL); sección única de tareas
  programadas con los cuatro cron (`publish_scheduled`, `orion_purge_submissions`,
  `orion_retry_form_emails` y `clearsessions`, nativo de Django); meta de rendimiento de
  la v1 (Lighthouse 95+ en celular, LCP < 2,5 s) y cómo medirla a mano.
- `orion_check_conventions`: reporta texto fijo sin marcar para traducir, imágenes sin
  texto alternativo y traducciones vacías o dudosas, en los templates y catálogos de las
  apps propias del proyecto. Solo informa (nunca falla).
- Pruebas de punta a punta con Playwright (`tests/e2e/`, `pipenv run test-e2e-postgres` /
  `test-e2e-mysql`): alta y publicación de una página en el admin, credenciales
  inválidas, JavaScript bajo la CSP estricta, navegación entre páginas y envío de un
  formulario, todo con un navegador real.
- Guías para desarrolladores y agentes en `docs/guias/`: crear un bloque de contenido
  propio, crear un tipo de página propio, y una guía editorial para crear un
  formulario desde el constructor del admin.

- `ORION_PROJECT_BLOCKS` suma bloques del proyecto a las páginas de Orion, sin tipos de
  página propios ni migraciones en el paquete.
- Bloques **Video** (MP4 o WebM de la biblioteca de documentos, con portada, modo con
  controles o ambiente, y formato horizontal o vertical) y **Carrusel** (diapositivas con
  imagen, video, título, texto y enlace; a todo el ancho o en tarjetas).
- `ORION_VIDEO_MAX_UPLOAD_MB` (100 por defecto) y comprobación del contenido de MP4 y WebM.
  Quien define `ORION_DOCUMENT_EXTENSIONS` debe sumar `mp4` y `webm`.
- `client_max_body_size` en la guía de Nginx: sin esa línea se rechazan las subidas de más
  de 1 MB.
- Antetítulo opcional en los bloques con título, y ancla opcional en todos los bloques.
  Los enlaces a una página pueden apuntar a una de sus secciones, y un ítem de menú con
  ancla no se marca como actual. Un proyecto que reemplazó `hero.html` debe sumar el
  antetítulo, y uno con un campo `anchor` propio no debe repetir el `id` en su plantilla.
- Bloques **Pasos** (2 a 12 pasos numerados), **Cuenta regresiva** (hasta una fecha límite,
  calculada en el navegador, con mensaje opcional al terminar) y **Cinta** (frases y logos
  que se deslizan, con pausa, quieta sin JavaScript o con movimiento reducido). Quien tiene
  tipos de página propios sobre `BodyPage` debe ejecutar `makemigrations`: cambia la
  definición de los bloques, no el contenido.
- Etiqueta opcional por tarjeta y ajuste de imagen del bloque Tarjetas (recortada o
  completa), y `data-block-style` en la envoltura de cada bloque con un estilo distinto del
  de por defecto, para pintar bandas de borde a borde sin depender del marcado interno.
- `ORION_BLOCK_REVEAL` (apagado por defecto): los bloques, salvo el primero, aparecen con
  un fundido al entrar en pantalla. Sin JavaScript, con movimiento reducido, en la vista
  previa y al imprimir se ven completos, y si el navegador no responde se muestran todos.
- `orion-start` entrega a cada proyecto un `AGENTS.md` y un `CLAUDE.md` con las reglas para
  construir el sitio con un asistente de IA (con el nombre del proyecto), y la guía
  `docs/guias/trabajar-con-ia.md`: criterio de bloques de Orion o propios, skills por fase,
  qué revisar a mano y problemas típicos de los bloques propios.
- Guías `docs/guias/empezar.md` (de la máquina preparada al sitio funcionando, con el
  asistente de IA cargado con las reglas del proyecto) y `docs/guias/estilos-y-diseno.md`
  (CSS propio, estilos de bloque, tamaños de imagen y templates sobrescritos).

### Changed

- El `Pipfile` que genera `orion-start` apunta a `https://github.com/fscoscia/orion-cms.git`
  en lugar del marcador `<organization>`, y el `AGENTS.md` enlaza las guías. El README
  corrige las URLs de instalación.

- **Atención:** con django-axes, `client.login()` no funciona en las pruebas de los
  proyectos; usar `client.force_login()`.
- **Atención:** las plantillas de un proyecto con scripts propios necesitan
  `nonce="{{ request.csp_nonce }}"`, y los fragmentos de código con `onclick=` o enlaces
  `javascript:` dejan de ejecutarlos.
- Los slugs de páginas, categorías y etiquetas van sin tildes
  (`WAGTAIL_ALLOW_UNICODE_SLUGS = False`).
- `orion.core.blocks` pasó de módulo a paquete; las importaciones públicas
  (`from orion.core.blocks import LinkBlock`) no cambian.
- El README indica declarar `TEMPLATES[0]["DIRS"]` en el proyecto para reemplazar
  templates de Orion por nombre.
- El email usa TLS por defecto salvo que `EMAIL_USE_SSL` esté activado. **Atención:** un
  proyecto con `EMAIL_HOST` cuyo servidor SMTP no soporta STARTTLS debe definir
  `EMAIL_USE_TLS=false`.
- **BREAKING:** las rutas de Orion se suman (`urlpatterns += orion_urlpatterns`) en lugar
  de incluirse con `include("orion.urls")`.
- El idioma de cada página lo decide su URL (el idioma base sin prefijo); el idioma del
  navegador del visitante se ignora.

### Fixed

- `orion_generate_renditions` también regenera los recortes cuyo archivo se perdió del
  almacenamiento: antes los daba por existentes y la imagen salía rota (404).
- El aviso de publicación programada detenida salía en inglés con dos o más atrasadas:
  faltaba una forma del plural en español; una prueba revisa todos los plurales.
- Leaflet incluido con sus imágenes y sin la referencia a un mapa de código ausente, que
  hacía fallar `collectstatic` con nombres con hash.
- Pruebas de la ruta del admin que dependían del orden de ejecución, y pruebas de ajustes
  que dependían de las variables del `.env` de quien las corre.
- `.env.example` incluye `DATABASE_CONN_MAX_AGE`; una prueba verifica que lista toda
  variable que leen los ajustes base.
- Documentado que `pipenv run` carga `.env` pisando las variables del shell, y cómo
  apuntar las pruebas a las bases de Docker.
- Los proyectos generados leen su `.env` sin `pipenv`, en `manage.py`, Gunicorn y Passenger
  (`orion.settings.env.load_env_file`, con `python-dotenv` como dependencia nueva): las
  guías de deploy no arrancaban. En un proyecto existente, agregar la carga antes de
  importar `orion.settings.base` en `settings.py` (ver "Usar Orion en un proyecto").
- Los errores del servidor y los avisos se registran en la salida de errores del proceso
  (`LOGGING` en los ajustes base): fuera de `DEBUG` un error 500 no dejaba rastro.
- El `.gitignore` de los proyectos generados ignora `/static/`, `/media/` y `/assets/` solo
  en la raíz, sin perder los estáticos de las apps, y excluye `/private/`, con los adjuntos
  de formularios. En un proyecto existente, corregir esas líneas en su `.gitignore`.
- El CSS compilado de los proyectos generados se versiona y la plantilla trae uno inicial:
  sin ese archivo, fuera de `DEBUG` todas las páginas públicas respondían 500. En un
  proyecto existente, sacar `assets/` de su `.gitignore`, correr `pipenv run css-build` y
  commitear `assets/project/css/project.css`.
- Bajo una subruta (`SCRIPT_NAME`) el admin se abría sin el segundo factor: el 2FA, la CSP,
  la caché de página y el monitor de 404 reconocen ahora las rutas internas
  (`orion.core.paths`).
- La exportación CSV de envíos neutraliza lo que una planilla leería como fórmula.
- Una imagen guardada desde un comando se quedaba sin variantes, o el comando fallaba al
  terminar: fuera de una petición web ahora se generan en el momento.
