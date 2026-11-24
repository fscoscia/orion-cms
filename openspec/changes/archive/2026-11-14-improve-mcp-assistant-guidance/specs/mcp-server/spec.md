## ADDED Requirements

### Requirement: The schema tool states how formatted fields are written
La descripción completa de un bloque SHALL indicar, para cada campo de texto enriquecido, el
formato de entrada que acepta y las funciones permitidas, con un ejemplo corto, de modo que un
asistente no tenga que averiguarlo escribiendo.

#### Scenario: A title block
- **WHEN** el cliente pide el bloque `hero` y su título es un texto enriquecido de una sola
  función
- **THEN** el campo del título indica que acepta texto plano o HTML, que solo admite negrita
  y un párrafo, e incluye un ejemplo

#### Scenario: A body block
- **WHEN** el cliente pide un bloque cuyo cuerpo es un texto enriquecido
- **THEN** el campo indica las funciones que admite el bloque (por ejemplo, encabezados,
  listas y enlaces) y que el HTML fuera de ellas se descarta

### Requirement: Replacing a body is stated in the tool description
La descripción de `page_update_draft` SHALL decir que un campo de cuerpo se reemplaza por
completo, sin combinarse con el anterior, y que el cliente debe enviar todos los bloques que
quiere conservar.

#### Scenario: Description of the update tool
- **WHEN** el cliente lista las herramientas con la escritura permitida
- **THEN** la descripción de `page_update_draft` advierte que el cuerpo enviado reemplaza al
  guardado
