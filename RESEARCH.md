# Erdős 711 · 21 diciembre 2026

Estado: mejora parcial propuesta. El objetivo pendiente es probar que el máximo sobre m del menor entero L para el que existen a_i distintos en (m,m+L) divisibles por i, 1 ≤ i ≤ n, es a lo sumo n^(1+o(1)). La segunda pregunta pide que la diferencia entre ese máximo y el valor en m=n tienda a infinito. Esta última ya se deduce del resultado de van Doorn.

Selección entre problemas con premio en https://github.com/teorth/erdosproblems y https://erdosproblemaday.com/problem/711 . El #708 ya tiene una prueba anunciada y el #710 una solución propuesta. En el #711 la oferta histórica de 1.000 rupias figura en Chen y Korsky. El pago actual no está confirmado. La cota parcial no resuelve la conjetura.

Referencias
- https://erdosproblems.ai/wiki/problems/integer_sequences/E0711 enunciado y fuentes originales, incluido Erdős 1992, p. 36.
- https://arxiv.org/abs/2601.16972 van Doorn.
- https://arxiv.org/abs/2607.26450v2 Chen y Korsky. Su cota inferior refuta la propuesta O(n log n), compatible aún con n^(1+o(1)). La etiqueta de refutación de https://aixiv.online/problems/erdos-711 no basta para dar por resuelto el enunciado.

Intentos: el máximo puntual de divisores conserva la pérdida subpolinómica. Shiu y el segundo momento de tau dieron primero una pérdida log^(4/3). La selección de clases diádicas y un cuarto momento ponderado bajaron la potencia a 2/3. Contar directamente el cociente complementario permitió llegar a 1/3 sin usar Shiu. La prueba está en README.md. Las pruebas finitas de check.py son solo controles.
Bloqueo: incluso con multiplicidades constantes, el recuento actual compara s L³ con un término diagonal de escala s² cuando la unión casi tiene tamaño s. Paso siguiente: estudiar dos proyecciones simultáneas de cada camino, con puntos interiores en razones 1/2 y 1/3, y acotar su correlación fuera de la diagonal. No hay prueba del exponente 1+o(1).
Revisión adversarial por agente completada sin objeciones. Publicado en https://github.com/JesusC97/erdos-711-distinct-multiples (1415c2d). Acuse N39PS7 del envío parcial. Dictamen pendiente.

## 21 de diciembre, segunda etapa
Corrección bibliográfica. El manuscrito de Lasu Shin en https://github.com/La5u/erdos-711 ya da F(n) << n^(4/3)/(log(2n))^(1/3), mejor que la cota de nuestra primera nota. Por tanto esa cota no es récord. El teorema 3 permite centrarse en las filas primas. En https://github.com/1337isnot1337/solved-conjectures/issues/1367 hay reducciones y condiciones para la casi igualdad. El objetivo sigue siendo una reducción en el exponente, para todo origen.
Experimento de perfiles de entropía en experiments/star_lp.py y anotaciones en experiments/threshold.md. La relajación de dimensión 4 sobre F3 no excluye los exponentes críticos. Es un diagnóstico, no una deducción para los enteros.

## Revisión externa N39PS7
https://erdosproblemaday.com/submission/n39ps7 . Dictamen PARTIAL recibido el 21 de diciembre. Se comprobaron el cuarto momento con pesos y el cálculo de exponentes, y se ejecutó check.py. La revisión no cubrió línea por línea el recuento en las secciones 3 y 4. La cota de Shin es anterior y más fuerte. Siguen pendientes la ganancia en el exponente y el objetivo 1+o(1).
En PATHS.md se explicita el recuento omitido en la revisión. El término diagonal r|V| de E permanece incluso eliminando todos los pares distintos. Para ahorrar una potencia hace falta evitar la sustitución de los caminos por la energía total, o aumentar el recuento inferior.
