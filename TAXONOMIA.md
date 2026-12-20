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


## Descubre tu película: tramas y enfoques

La interfaz presenta **ELIGE LA TRAMA** (11 opciones) y **ELIGE EL ENFOQUE** (6). Los `data-key`/valores internos de `crime` y `tone` **no se renombran**; los rótulos sí se han depurado.

### Tramas (`crime`): rótulos y criterios
- `asesino` — **Asesinos en serie**: criminales con asesinatos reiterados o patrón serial relevante, no cualquier homicidio.
- `atraco` — **Atracos y robos**: golpe, robo o sus consecuencias como elemento central.
- `familiar` — **Crimen familiar**: delito cometido contra cónyuge, pareja, expareja u otro familiar; la relación víctima-responsable es esencial. Ejemplos: *Crimen perfecto*, *Perdición*.
- `corrupcion` — **Corrupción y chantaje**: abuso de poder, cohecho, extorsión, chantaje o manipulación institucional; no solo policía.
- `conspiracion` — **Conspiraciones**: tramas secretas organizadas **de gran alcance** que involucran redes de poder, grupos clandestinos, instituciones, servicios de inteligencia u organizaciones influyentes. Ejemplos: *Conspiración* (1997), *Los tres días del cóndor*, *Chinatown*. Un engaño doméstico o un plan para robar no constituyen una gran conspiración.
- `mafia` — **Mafia y crimen organizado**: el hampa, bandas y organizaciones criminales tienen peso relevante en el relato.
- `venganza` — **Venganza**: deseo de revancha como motor narrativo relevante.
- `desaparicion` — **Secuestros y desapariciones**: desaparición o rapto especialmente relevante para el conflicto.
- `caza` — **Persecuciones y fugitivos**: huida, persecución y búsqueda de una persona centrales en el argumento.
- `asesinato` — **Asesinato**: homicidio central aunque el espectador conozca al autor; no usar indiscriminadamente por homicidios incidentales.
- `espionaje` — **Espionaje**: agentes y operaciones de información secreta/contraespionaje.

Asignar hasta tres tramas solo si cada una está justificada; **cero tramas** está permitido cuando ninguna de las once representa la película con suficiente precisión (*Parásitos*, por ahora). Esa película sigue accesible por géneros y archivo.

### Enfoques (`tone`)
- `thriller` — **Tensión y acción**.
- `investigacion` — **Investigación criminal**: incluye pesquisas de policías, detectives privados, periodistas y otros investigadores; no confundir con el género Policíaco, reservado a cuerpos oficiales.
- `psicologico` — **Tensión psicológica**.
- `humor` — **Humor negro**.
- `erotico` — **Erotismo y suspense**.
- `judicial` — **Juicios y tribunales**.
- `futurista` — **Futurista**: el relato negrocriminal se desarrolla en una realidad futura, tecnológica o de ciencia ficción claramente central en la ambientación. No se asigna a una película simplemente por su estética oscura ni a un relato de superhéroes ambientado en el presente. Ejemplos iniciales: *Blade Runner* y *Atmósfera cero*. *The Batman* no se etiqueta automáticamente como futurista.

Las etiquetas deben reflejar un tratamiento **dominante o claramente importante**. Dejar una sola etiqueta es mejor que asignar otras por completar.

## Ficha de película y créditos

Cada objeto JSON incluye **`screenplay`** (guionista/s del film) y **`actors`** (reparto destacado). Distinguir al guionista de adaptaciones de novelistas y autores del argumento: especificar el papel si se menciona a ambos. Preferir créditos oficiales, filmotecas, archivos cinematográficos, distribuidores y festivales. La ficha de Blogger presenta dirección, guion, reparto, sinopsis breve y etiquetas separadas en **Géneros**, **Trama** y **Enfoque**, además de JustWatch. No extender innecesariamente la sinopsis ni introducir spoilers.

Como contraste de créditos históricos de títulos menos conocidos: [Dos horas para matar — Première](https://www.premiere.fr/film/deux-heures-a-tuer/), [Tres momentos de angustia — AlloCiné](https://www.allocine.fr/film/fichefilm-37182/casting/), [El extraño viaje — ICAA](https://sede.mcu.gob.es/CatalogoICAA/es-es/Peliculas/GetPdf?Pelicula=307550), [Atraco perfecto — Cinémathèque française](https://www.cinematheque.fr/expositions-virtuelles/kubrick/item.php?id=3&lang=en).

**Control:** ejecutar `scripts/verificar_catalogo.py` tras cada alta o corrección para vigilar etiquetas permitidas, créditos y enlace JustWatch.


## Recomendador: filtros opcionales

La persona puede seleccionar solo una trama, solo un enfoque (incluido Futurista), o ambos. Sin ninguna selección el botón permanece desactivado; la coincidencia entre dos filtros es una intersección. Se evita exigir una trama para encontrar todas las películas futuristas. Se conservan las diez categorías de género.
