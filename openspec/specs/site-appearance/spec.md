# site-appearance Specification

## Purpose
Define el ajuste "Apariencia" con el que un administrador cambia colores, tipografía, tamaño de letra y esquinas del sitio sin código, y cómo se aplica y se restablece.

## Requirements

### Requirement: Appearance is a site setting for administrators
El sitio SHALL tener un ajuste "Apariencia" que solo ven y cambian los Administradores y
superusuarios; un Editor MUST ser rechazado al intentar usarlo.

#### Scenario: Administrator
- **WHEN** un Administrador abre los ajustes del sitio
- **THEN** ve "Apariencia" y puede guardar cambios

#### Scenario: Editor
- **WHEN** un Editor intenta abrir la pantalla de apariencia
- **THEN** no la ve en el menú y su URL lo rechaza sin cambiar nada

### Requirement: An empty appearance changes nothing
Sin valores guardados, el sitio SHALL verse exactamente igual que sin este ajuste y MUST NOT
agregar nada al `<head>`.

#### Scenario: No values
- **WHEN** el ajuste no tiene ningún valor
- **THEN** la página no incluye la etiqueta de apariencia

### Requirement: Colors are free and generate the tones the design uses
El administrador SHALL elegir el color principal y el de acento con un selector de color
libre. El color principal SHALL generar la escala de tonos de `--color-primary-*` y el de
acento los dos tonos de `--color-accent-*`. Un valor que no sea un color hexadecimal de seis
dígitos MUST rechazarse al guardar.

#### Scenario: Primary color
- **WHEN** el administrador elige un color principal y guarda
- **THEN** las páginas definen las variables `--color-primary-50` a `--color-primary-900`
  derivadas de ese color

#### Scenario: Invalid color
- **WHEN** se envía un color con un formato que no es hexadecimal
- **THEN** el formulario lo rechaza con un error de validación y no guarda nada

### Requirement: Typography comes from Orion's own fonts
El administrador SHALL elegir una combinación de tipografías de una lista fija. Las fuentes
SHALL servirse desde el propio sitio en woff2 con `font-display: swap`; el sitio MUST NOT
hacer peticiones a servicios de fuentes externos. Solo se precarga la combinación elegida.

#### Scenario: A pairing is chosen
- **WHEN** el administrador elige una combinación y guarda
- **THEN** las páginas definen `--font-sans` y `--font-display` con esa combinación y
  precargan sus archivos

#### Scenario: No external requests
- **WHEN** se carga una página con cualquier combinación
- **THEN** ninguna petición de fuentes sale del dominio del sitio

### Requirement: Text size and corners are fixed choices
El administrador SHALL elegir el tamaño base de letra (chico, mediano, grande) y las esquinas
(rectas, suaves, redondeadas) entre opciones fijas, que se aplican a todo el sitio.

#### Scenario: Large text
- **WHEN** el administrador elige tamaño grande y guarda
- **THEN** el tamaño base de letra de las páginas aumenta respecto al mediano

### Requirement: Only validated values reach the CSS
Lo que se escribe en el CSS MUST salir solo de valores ya validados (colores hexadecimales y
opciones de listas fijas); el texto libre del administrador MUST NOT llegar al CSS.

#### Scenario: Attempted injection
- **WHEN** se envía como color un valor que incluye `}` o `</style>`
- **THEN** el formulario lo rechaza y la página no lo contiene

### Requirement: The appearance wins over the project's styles
El CSS de apariencia SHALL cargarse después del CSS de Orion y del proyecto, de modo que sus
valores prevalezcan sobre las variables de ambos.

#### Scenario: Project redefines a color
- **WHEN** el proyecto redefine `--color-primary-600` y el administrador elige otro color
  principal
- **THEN** la página usa el elegido por el administrador

### Requirement: Contrast is reported but never blocks
El formulario SHALL informar el contraste entre el color principal y el texto blanco y
avisar si es insuficiente, sin impedir guardar.

#### Scenario: Low contrast
- **WHEN** el administrador elige un color con contraste bajo
- **THEN** el formulario muestra un aviso y deja guardar

### Requirement: The appearance can be restored
El ajuste SHALL ofrecer un botón "Restablecer" que borra todos los valores y devuelve el
diseño de Orion y del proyecto; MUST quedar registrado quién lo hizo y cuándo.

#### Scenario: Reset
- **WHEN** el administrador restablece la apariencia
- **THEN** el ajuste queda vacío, el sitio vuelve a su diseño original y el registro anota
  la acción con su autor

### Requirement: Saving empties the page cache
Guardar o restablecer la apariencia SHALL vaciar la caché de páginas, para que los
visitantes vean el cambio de inmediato.

#### Scenario: Cached page
- **WHEN** hay una página en caché y el administrador guarda la apariencia
- **THEN** la siguiente visita recibe la página con el nuevo diseño
