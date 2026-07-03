# UNO — Agente IA con Minimax y poda alfa-beta

Implementación completa del juego de cartas **UNO** en Python con un agente inteligente
que decide sus jugadas usando **Minimax con poda alfa-beta e Iterative Deepening Search (IDS)**.

Proyecto de *Introducción a la Inteligencia Artificial* (ITLA).

## Contenido

- **Juego de UNO completo**: mazo oficial de 108 cartas, cartas especiales
  (Saltar, Reversa, +2, Comodín, +4), reciclaje del descarte y sistema de puntos.
- **Agente Minimax**: búsqueda adversarial con poda alfa-beta, límite de tiempo
  configurable y profundización iterativa.
- **6 heurísticas de evaluación**: cartas restantes, estado UNO, diversidad de colores,
  cartas especiales, presión de oponentes y valor de cartas altas.
- **Benchmarking**: el agente se enfrenta a 4 tipos de oponentes (Random, Greedy,
  Worst y otra IA experta) con distintas configuraciones de heurísticas y tiempo.
- **Visualizaciones**: gráficas de tasa de victoria, nodos expandidos y profundidad
  del árbol con matplotlib.

## Cómo ejecutarlo

Abrir [`uno.ipynb`](uno.ipynb) en Jupyter o Google Colab y ejecutar las celdas en orden.
La última sección corre el benchmark completo y una partida de demostración IA vs Greedy.

Dependencias: `matplotlib`, `numpy` (preinstaladas en Colab).
