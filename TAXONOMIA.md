# FILMOTECA NOIR — Taxonomía editorial de géneros
Vigente desde el 29 de noviembre de 2026. Aplicable a todas las futuras incorporaciones.

## Norma obligatoria
- `genres` es una **lista ordenada**: primer elemento = **género principal**; segundo y tercero = **secundarios**.
- **Mínimo 1, máximo 3**, sin repetir etiquetas, sin etiquetas de relleno. Un solo género es válido.
- Las películas aparecen en todos los filtros de los géneros que contengan, sean principales o secundarios.
- No confundir **géneros** (`genres`) con **tipo de crimen** (`crime`) o **estilo** (`tone`) del recomendador. No cambiar esas claves.
- La prueba decisiva: cuando alguien elige un género, ¿encuentra las películas que esperaría ver?

## Los diez géneros

1. **Cine negro clásico.** Tradición noir de los años treinta a los cincuenta: detectives duros, fatalismo, sombras, femmes fatales, traición, ambigüedad moral; incluye los grandes antecedentes del cine de gánsteres de los años treinta. No basta con ser antigua o en blanco y negro. Ejemplos: *Perdición*, *El halcón maltés*; *Scarface (1932)* como antecedente junto a Gánsteres.
2. **Policíaco.** Investigación criminal desarrollada por **policías o cuerpos oficiales**. Incluye pesquisa, procedimiento y persecución policial. No usar para detectives privados, periodistas ni justicieros por el mero hecho de investigar. Ejemplos: *La ciudad desnuda*, *Seven* y *L.A. Confidential*.
3. **Cine de detectives.** Investigaciones conducidas por **detectives privados u otros investigadores no policiales** cuando la pesquisa es el eje del relato (por ejemplo, vigilantes detectivescos, periodistas que investigan un caso). Ejemplos: *El halcón maltés*, *Chinatown*, *Retorno al pasado*.
4. **Thriller criminal.** Suspense sostenido, tensión, amenaza, persecuciones y peligro asociados al crimen. El espectador debe esperar algo como *Seven*, *La jungla de cristal*, *El silencio de los corderos*. No es la etiqueta por defecto de cualquier película sobre delitos.
5. **Neo-noir.** Reinvención moderna, visual o narrativa del noir: estilización distintiva, ironía, rupturas o relecturas personales. Ejemplos: *Pulp Fiction*, *Fargo*, *Sin City*. Una película contemporánea de relato negro clásico no es neo-noir automáticamente: *L.A. Confidential* se cataloga como Policíaco / Thriller criminal.
6. **Gánsteres.** Mafia, crimen organizado, bandas y jefes del hampa con un peso protagonista, tanto desde dentro como desde la investigación que los enfrenta. Ejemplos: *El padrino*, *Scarface (1932)*; también *The French Connection* y *Black Rain* como secundarios por las organizaciones criminales que muestran.
7. **Cine de atracos.** Preparación, ejecución **o consecuencias de un golpe/robo** como núcleo argumental. Ejemplos: *La jungla de asfalto*, *Atraco perfecto*, *Reservoir Dogs*.
8. **Cine de espías.** Agentes secretos, espionaje, contraespionaje y operaciones de inteligencia. Ejemplo: *Agente 007 contra el Dr. No*. No se etiqueta automáticamente como Thriller criminal.
9. **Comedia negra.** Humor que nace de la muerte, el crimen, la violencia, el absurdo cruel y la inmoralidad. Modelo: *Arsénico por compasión*, no *Superdetective en Hollywood* (comedia policial/de acción). Ejemplos del catálogo: *Fargo*, *El extraño viaje* y *Pulp Fiction*.
10. **Drama judicial.** Acusación, defensa, pruebas, juicio o deliberación judicial como centro del argumento. Ejemplos: *12 hombres sin piedad*, *Testigo de cargo*.

## Ejemplos de etiquetas ordenadas
```json
{"title":"SCARFACE, EL TERROR DEL HAMPA","genres":["Gánsteres","Cine negro clásico"]}
{"title":"FARGO","genres":["Comedia negra","Neo-noir","Policíaco"]}
{"title":"L.A. CONFIDENTIAL","genres":["Policíaco","Thriller criminal"]}
{"title":"EL PADRINO","genres":["Gánsteres"]}
{"title":"AGENTE 007 CONTRA EL DR. NO","genres":["Cine de espías"]}
```

## Control de calidad
Al incorporar o actualizar películas, ejecutar `python scripts/verificar_catalogo.py`. No modificar el HTML para altas de películas: la página lee `peliculas.json` directamente de GitHub; para nuevas **categorías** sí hará falta adaptar la página de Blogger.
