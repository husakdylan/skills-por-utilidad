---
name: video-con-react
description: "Hacer videos programando con React (Remotion u otra herramienta parecida): escenas como componentes, tiempos en frames, datos por props y render verificado. Usar cuando el video se genera por código en vez de editarse a mano."
---

# Video con React

Un video por código es una página web con reloj: cada frame es un
estado de la pantalla. Tratalo como software, no como edición manual.

## Antes de empezar

- Confirmá formato y destino: horizontal, vertical o cuadrado,
  duración, resolución y fps. Eso define la composición entera.
- Avisá si la herramienta pide registro o licencia paga según el
  tamaño de la empresa, antes de instalar nada.
- Guion primero, código después: lista de escenas con qué se ve, qué
  se lee y cuánto dura cada una.

## Cómo armarlo

- Una escena por componente, con su duración en frames explícita.
  Nada de tiempos escondidos en animaciones sueltas.
- Los textos, precios, nombres e imágenes entran por props o un
  archivo de datos: cambiar el contenido no debe exigir tocar el
  diseño.
- Animá con el frame actual como única fuente de verdad. Si una
  animación depende del reloj real, el render sale distinto cada vez.
- Fuentes e imágenes locales o con licencia clara; nada de enlaces
  que puedan caerse a mitad del render.
- Audio: pista separada con su volumen medido, y subtítulos como
  datos con tiempos, no quemados a ojo.

## Verificar

- Render de prueba corto y mirado frame a frame en los cortes de
  escena: ahí se esconden los saltos.
- Revisar que ningún texto se corte en el formato más chico.
- El render final se compara contra la vista previa aprobada antes
  de entregar.
