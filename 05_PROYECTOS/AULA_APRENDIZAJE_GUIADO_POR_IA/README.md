# Aula de Aprendizaje Guiado por IA

**Proyecto aplicativo estructural del ecosistema WAIPL**, vinculado al Laboratorio **I+D+I+e+A** en e-Learning e Inteligencia Artificial y precursor embrionario del futuro Campus IA. Mantiene autonomía funcional y documental.

El código fuente y el expediente técnico-operativo residen en el repositorio privado [Aula-Aprendizaje-Guiado-por-IA](https://github.com/wmejiasbcn-tech/Aula-Aprendizaje-Guiado-por-IA). Este directorio es el registro institucional; no sustituye al repositorio de desarrollo ni a la aplicación alojada en Lovable.

## Estado actual del tutor

**HECHO — implementación:** el repositorio técnico contiene un tutor generativo Gemma 4 mediante Cloudflare Workers AI (`@cf/google/gemma-4-26b-a4b-it`) con respaldo guiado determinista. El tutor determinista sigue existiendo como fallback y para el modo de evaluación A0. La integración y el prompt están implementados en el código privado.

**HECHO — experiencia comunicada por William:** William ha confirmado que realizó la primera semana de aprendizaje con Gemma 4 como tutora. El equipo está afinando el comportamiento pedagógico: feedback sustentado en evidencia, ausencia de sobreelogio, no repetición de comprobaciones ya demostradas, preguntas no automáticas y respeto al cierre de sesión.

**LÍMITE DE EVIDENCIA:** no se declara aquí que el bundle público de Lovable incorpore el último código de GitHub. La publicación y el estado efectivo del proveedor en producción se verifican por separado de la implementación y de la experiencia en la vista previa.

## Qué es

Entorno digital de aprendizaje guiado en español, iniciado con el Hugging Face Agents Course. Reúne itinerario formativo, sesiones, contenidos, seguimiento, comprobaciones y registro del progreso. Su experiencia aplicada permite investigar y mejorar metodologías de aprendizaje digital y tutorización con IA bajo supervisión humana.

## Arquitectura del tutor

- Gemma 4 mediante Cloudflare Workers AI.
- Respaldo guiado determinista.
- Contratos diferenciados por modo tutorial.
- Contexto del Aula, agenda, actividad, recursos verificados e historial.
- Registro de interacciones que distingue respuestas generativas (`llm`) y respuestas de respaldo (`guided_system`).
- Evaluación A0 sin llamada generativa.

El contrato pedagógico del prompt evita elogios vacíos, valora la respuesta según evidencia, identifica carencias concretas, evita preguntas y ejercicios automáticos y respeta las solicitudes explícitas de cierre. La sesión inaugural de Unidad 0 tiene una instrucción específica para presentar el curso completo antes de comenzar Python.

## Vinculación con I+D+I+e+A

El proyecto se vincula al corpus propio del Laboratorio I+D+I+e+A:
- **e — e-Learning:** educación, formación, transferencia de conocimiento y aprendizaje mediante entornos y metodologías digitales.
- **A — Inteligencia Artificial:** estudio de agentes, tutorización asistida, personalización, evaluación y sistemas basados en IA.

La relación es de adscripción temática, investigación aplicada y posible transferencia de conocimiento. El Aula conserva su autonomía. Sus datos personales de estudio no se incorporan automáticamente al corpus del laboratorio.

## Proyección: Campus IA

El Aula es proyecto embrionario y experiencia piloto precursora del futuro Campus IA de WAIPL. No es el Campus IA ni aprueba por sí sola su arquitectura.

## Plataforma y repositorio

- Plataforma de construcción y alojamiento: Lovable.
- Aplicación: https://aula-progreso-guiado.lovable.app/
- Repositorio técnico privado: https://github.com/wmejiasbcn-tech/Aula-Aprendizaje-Guiado-por-IA
- Arquitectura de aplicación: TanStack Start, React y TypeScript; Supabase/PostgreSQL y autenticación; Drizzle; Vitest.

## Separación de estados

| Dimensión | Estado documentado |
|---|---|
| Código del tutor Gemma 4 | Implementado en el repositorio privado |
| Fallback determinista | Implementado |
| Contrato pedagógico de feedback/cierre | Codificado en `tutor-prompt.ts` |
| Uso generativo en vista previa | Evidencia histórica de filas `role='llm'` del 23–25-11-2026 |
| Primera semana con Gemma 4 | Confirmada por William |
| Configuración actual de secretos | No se declara sin consulta efectiva del entorno |
| Coste actual del proveedor | No se declara sin consulta de consumo/facturación |
| Bundle público con la última integración | No acreditado en esta ficha |
| Publicación de los cambios recientes | No declarada |

## Gobernanza

- **William:** autoridad de decisión y autorización del proyecto.
- **Carla:** coordinación, construcción y documentación dentro del alcance autorizado.
- **SENTINEL:** verificación de entregas y contraste de evidencias.

Los cambios distinguen implementación, configuración, llamadas reales, validación y publicación. No se atribuye a la aplicación una capacidad solo por su diseño o documentación.

## Dónde reside cada parte

- **Registro institucional:** este directorio del repositorio madre.
- **Investigación y relación metodológica:** corpus del Laboratorio I+D+I+e+A, sin incorporación automática de datos personales.
- **Aplicación:** proyecto Lovable.
- **Código y expediente técnico:** repositorio privado del Aula.
