## ADDED Requirements

### Requirement: Page write tools describe the shape of their fields
Las herramientas de escritura de páginas SHALL describir el argumento `fields`: pares de
nombre de campo y valor, con el título y el slug dentro de él, y un campo de cuerpo como una
lista de bloques con su tipo y su valor, con un ejemplo mínimo.

#### Scenario: Fields of the create tool
- **WHEN** el cliente lista las herramientas con la escritura permitida
- **THEN** la descripción de `fields` de `page_create_draft` menciona que el título va
  dentro de `fields` y la forma de un cuerpo con un ejemplo

#### Scenario: Same description in the update tool
- **WHEN** el cliente lista las herramientas con la escritura permitida
- **THEN** `page_update_draft` describe `fields` igual que `page_create_draft`

### Requirement: The schema tool shows the shape of a body field
Para cada campo de cuerpo de un tipo de página, el esquema SHALL indicar que es una lista de
bloques con `type` y `value`, con un ejemplo armado con el primer bloque del cuerpo.

#### Scenario: Body field of a page type
- **WHEN** el cliente pide el esquema
- **THEN** el campo de cuerpo de `orion_pages.contentpage` incluye su forma y un ejemplo cuyo
  `type` es un bloque que existe en ese cuerpo
