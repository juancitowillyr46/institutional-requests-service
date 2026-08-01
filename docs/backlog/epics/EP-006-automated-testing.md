# EP-006 Pruebas automatizadas

## Objetivo

Cubrir el comportamiento principal de la API y del servicio consumidor con pruebas automatizadas.

## Problema que Resuelve

Sin pruebas, la solucion queda fragil y no demuestra dominio tecnico durante la sustentacion.

## Valor de Negocio

Reduce riesgo de regresiones y valida que la implementacion cumple la prueba tecnica.

## Actores

Equipo de desarrollo
Revisor tecnico

## Dominios Involucrados

Testing
Request
Health

## Reglas de Negocio Relacionadas

- Deben existir pruebas para creacion valida.
- Deben existir pruebas para datos invalidos.
- Deben existir pruebas para duplicados.
- Deben existir pruebas para consultas y actualizacion de estado.
- Deben existir pruebas para health checks.

## Flujo de Negocio

1. Se implementan pruebas unitarias.
2. Se implementan pruebas de integracion.
3. Se valida la cobertura de los casos exigidos por la prueba.

## Historias Candidatas

- Probar creacion de solicitudes validas.
- Probar rechazo de datos invalidos.
- Probar duplicados.
- Probar consulta existente e inexistente.
- Probar actualizacion de estado.
- Probar endpoints de salud.

## Base Tecnica de Referencia

- Pytest.
- Fixtures de base de datos.
- Cliente de test FastAPI.

## Metricas de Exito

- Todos los casos obligatorios cubiertos.
- Pruebas ejecutables localmente y con Docker.

## Fuera de Alcance

- E2E con navegador.
- Performance testing.

## Preguntas Abiertas

- ¿Se medira coverage minimo en la entrega?

## MVP

Si.

## Estado

Pendiente.

