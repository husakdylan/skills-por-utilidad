---
name: react-rapido
description: "Escribir o revisar código React/Next.js rápido y simple: servidor primero, sin cascadas de pedidos, carga perezosa y medir antes de optimizar. Usar en proyectos React o Next.js."
---

# React Rápido

Usar al escribir o revisar código React/Next.js buscando que cargue
rápido y se mantenga simple.

## Reglas prácticas

- Renderizar en el servidor todo lo que no necesita interacción; el
  cliente solo para lo que responde al usuario.
- No pedir datos en cascada: si dos pedidos no dependen entre sí,
  lanzarlos juntos; si una lista pide un dato por fila, traerlo en una
  sola consulta.
- Cargar con pereza lo pesado y poco usado (editores, gráficos, mapas)
  para que no frene la primera pantalla.
- Imágenes optimizadas y con tamaño declarado; fuentes con pocos pesos.
- Estado lo más cerca posible de donde se usa; no subir todo a un
  contexto global por costumbre.
- Medir antes de optimizar: tiempos reales de carga y de respuesta, no
  sensaciones. Anotar qué se midió y en qué pantalla.

## Al revisar

- Buscar consultas repetidas, componentes que se re-renderizan sin
  motivo y paquetes grandes importados por una sola función.
- Corregir en tandas chicas, verificando lint, tipos, tests y build
  antes de dar cada tanda por buena.
