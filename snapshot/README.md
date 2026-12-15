# OEIS: enunciados abiertos en Formal Conjectures

Corte: **12 de diciembre de 2026**. El ZIP contiene **371 declaraciones** etiquetadas
`research open`, en **228 módulos Lean**. No son 371 problemas independientes:
una secuencia puede tener varios enunciados o variantes.

- **INDICE.md**: índice navegable por número OEIS, nombre Lean y línea.
- **indice-completo.csv**: las 371 declaraciones, con enlaces y temas AMS.
- **cola-de-trabajo.csv**: 368 filas tras apartar tres refutaciones externas conocidas.
  No es una certificación de que no existan otras pruebas o refutaciones externas.
- **FormalConjectures/OEIS/**: los 228 archivos originales, sin modificaciones.
  Cada módulo puede incluir declaraciones ya resueltas, lemas y tests que no forman parte de la cola.

Los enunciados ya están escritos en Lean 4; la etiqueta abierta no implica que exista
una prueba completa ni que nadie haya resuelto el problema fuera del repositorio.
El campo PR relacionado enlaza avances parciales de la misma secuencia, cuando se
conocen, sin tratar la conjetura como resuelta por ese motivo.

Las refutaciones externas de A234360 (declaraciones 1, 3 y 4; contraejemplos
4722, 7588 y 3998) son de [Dev Singh](https://github.com/DevSingh05/oeis-a234360/blob/2dd137006c176c1b8780f50452e9a102f695d80c/OeisA234360/Main.lean).
[Verificación externa en Lean](https://isitsolved.com/lean/receipts/d0d38bb1bf4c) y [PR del autor](https://github.com/google-deepmind/formal-conjectures/pull/8359).
Las pruebas establecen la refutación, no que los contraejemplos sean los menores posibles.

## Fuente y uso con Lean

[Índice público](https://google-deepmind.github.io/formal-conjectures/data/conjectures.json), cotejado uno a uno con las etiquetas del
[commit `9c07ad104a66d835e6318480010d5c17f940adec`](https://github.com/google-deepmind/formal-conjectures/tree/9c07ad104a66d835e6318480010d5c17f940adec).
Toolchain del repositorio: `leanprover/lean4:v4.33.1`. Los archivos preservan sus avisos y
se distribuyen con la licencia Apache 2.0 incluida. Este ZIP no es un proyecto
compilable por separado: para editar o ejecutar Lean, usa el repositorio completo
en ese commit, que contiene las dependencias importadas.
