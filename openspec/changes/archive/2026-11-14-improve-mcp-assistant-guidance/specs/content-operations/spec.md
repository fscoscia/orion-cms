## ADDED Requirements

### Requirement: Omitted optional text is stored as the editor stores it
Al guardar un cuerpo, un campo de texto opcional que el llamador omite en un bloque MUST
guardarse vacío, igual que lo guarda el editor al dejarlo en blanco, y no como valor nulo.
Un valor enviado explícitamente MUST conservarse tal cual.

#### Scenario: Optional anchor omitted
- **WHEN** se guarda un bloque sin el campo `anchor`
- **THEN** el bloque guardado tiene `anchor` vacío, no nulo

#### Scenario: Explicit value kept
- **WHEN** se guarda un bloque con `anchor` igual a `servicios`
- **THEN** el bloque guardado conserva `servicios`

#### Scenario: Same result on create and update
- **WHEN** el mismo cuerpo se guarda al crear una página y al editar otra
- **THEN** los valores de los campos omitidos son iguales en ambas
