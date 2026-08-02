# Investigación: Contenerización y entrega

## Decisión 1: Docker Compose es el mecanismo canónico de ejecución local

- **Decisión**: La solución se levantará con `docker compose up --build` como comando canónico.
- **Razón**: Es el camino más directo, reproducible y fácil de revisar en una prueba técnica.
- **Alternativas consideradas**: Scripts personalizados de arranque, pero añaden fricción y complejidad innecesaria.

## Decisión 2: Backend, consumer y PostgreSQL vivirán en servicios separados

- **Decisión**: Cada componente principal tendrá su propio contenedor y su propia responsabilidad.
- **Razón**: Mantiene la separación operativa y deja clara la arquitectura de entrega.
- **Alternativas consideradas**: Un solo contenedor monolítico, pero eso dificulta revisión, diagnóstico y escalado local.

## Decisión 3: PostgreSQL usará volumen persistente local

- **Decisión**: La base de datos tendrá persistencia por volumen en Compose.
- **Razón**: Permite reinicios del stack sin perder datos, lo que ayuda a validar flujo completo y a depurar.
- **Alternativas consideradas**: Base efímera, pero eso hace más frágil la revisión técnica.

## Decisión 4: El orden de arranque se resolverá con salud de PostgreSQL

- **Decisión**: Se usará `healthcheck` en PostgreSQL y `depends_on` con condición de salud para backend y consumer.
- **Razón**: Es una estrategia simple y suficiente para una entrega local reproducible.
- **Alternativas consideradas**: Scripts de espera embebidos, pero agregan lógica auxiliar que no aporta valor real aquí.

## Decisión 5: Los puertos serán explícitos y mínimos

- **Decisión**: Solo se expondrán los puertos necesarios para revisión local.
- **Razón**: Reduce superficie de exposición y simplifica la validación técnica.
- **Alternativas consideradas**: Exponer puertos de forma amplia, pero eso contradice la simplicidad y la seguridad operativa.

## Decisión 6: Las variables de entorno serán documentadas con valores de ejemplo

- **Decisión**: `.env.example` contendrá placeholders claros para backend, consumer y PostgreSQL.
- **Razón**: La solución debe poder reproducirse sin secretos reales ni edición del código.
- **Alternativas consideradas**: Incluir valores reales o asumir configuración implícita, pero eso rompe la seguridad y la trazabilidad.

## Decisión 7: El consumer forma parte de la entrega aunque no sea dominio de negocio

- **Decisión**: El consumer se incluirá como servicio de la entrega local.
- **Razón**: La prueba lo contempla como parte del stack y ayuda a demostrar la integración completa.
- **Alternativas consideradas**: Excluirlo para simplificar, pero eso dejaría la entrega incompleta respecto al backlog.

## Decisión 8: El README será la guía operativa principal

- **Decisión**: El README raíz explicará el flujo de arranque, validación y uso local.
- **Razón**: Es la primera referencia que verá el revisor técnico.
- **Alternativas consideradas**: Distribuir la explicación en varios documentos, pero eso dificulta la revisión rápida.
