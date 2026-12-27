---
name: guiones-semanales
description: Analiza los resultados recientes de Fisiosportj.a en YouTube, TikTok y Facebook y propone los 14 guiones de la semana para Shorts de fisioterapia deportiva. Úsala cuando se pidan guiones, ideas de videos, el plan de contenido o "qué publico esta semana".
---

# Guiones semanales

Entrega 14 guiones listos para locutar, elegidos según lo que mejor ha funcionado. Responde en español, corto y sencillo.

## Datos fijos

- **Público:** pacientes y deportistas, no fisios. Sin tecnicismos.
- **Formato:** Short vertical con un personaje 3D y voz en off (Daniel, de ElevenLabs).
- **Ritmo:** 14 por semana, 2 al día, a las 13:00 y a las 18:45.
- **Objetivo:** cobrar por los anuncios de YouTube. Hace falta variedad: el contenido repetitivo no se monetiza.

Si la persona pide otra cantidad, tema o duración, manda lo que pida.

## Límites

- No generes voz, imágenes ni video: gastan créditos. Esta skill solo escribe texto.
- No publiques, programes ni edites nada en las redes.
- El repositorio es público. No guardes en él estadísticas privadas ni subas la carpeta `guiones/`.

## 1. Mira los resultados

Usa el conector Windsor.ai for Social Media, solo para leer. Saca los `account` con `get_connectors` y pide con `get_data`, `date_preset: "last_28d"`:

| Red | connector | Campos |
|---|---|---|
| YouTube | `youtube` | `video, video_title, published_at, video_length, views, average_view_percentage, subscribers_gained` |
| TikTok | `tiktok_organic` | `video_id, video_caption, video_create_datetime, video_duration, video_views_count, video_average_time_watched, video_full_watched_rate, video_new_followers` |
| Facebook | `facebook_organic` | `date, reels_description, reels_permalink_url, fb_reels_total_plays, post_video_avg_time_watched, post_video_followers` |

- `post_video_avg_time_watched` viene en milisegundos.
- No juzgues videos con menos de 48 horas: los datos llegan con retraso.
- Compara cada video con la mediana de su red, no con las otras redes: cuentan las vistas de forma distinta.
- Con pocos videos por tema, habla de indicios, no de conclusiones.

Si Windsor no responde, dilo, pide una captura de las estadísticas o sigue sin datos avisando de ello. Nunca inventes cifras.

Quédate con: los 3 mejores, los 3 peores, qué tienen en común y qué temas ya se han publicado.

## 2. Mira a los competidores (opcional)

`cd competidores && python3 comparar_canales.py` muestra los Shorts más vistos de otros canales. Si falla o YouTube lo bloquea, sáltalo y dilo; no intentes esquivar el bloqueo.

Copia el mecanismo que funciona (sorpresa, reto, historia), nunca el texto ni el guion.

## 3. Reparte los temas

Reparto de partida, que se ajusta según los resultados:

- **6 de dolor cotidiano o prueba casera**, de zonas distintas. Máximo 2 de hombro.
- **4 historias de deportistas**, a ser posible de actualidad.
- **4 mitos, errores o curiosidades del cuerpo.**

No pongas dos seguidos del mismo tipo ni de la misma zona, ni repitas un tema de los últimos 28 días sin un enfoque nuevo.

Para comparar duraciones, escribe 7 cortos (18-25 s) y 7 largos (30-35 s), repartidos entre los tres tipos.

## 4. Escribe cada guion

- **Primer segundo:** el dolor, el gesto o la sorpresa. Sin saludo, sin presentación y sin el nombre del test.
- **Una sola idea** por video.
- **Nombre técnico:** solo si aporta, y al final.
- **Final:** una pregunta fácil de contestar en comentarios, o una frase que enlace con el principio para que se repita.
- **Longitud:** la voz va a unos 13 caracteres por segundo. Un corto tiene 235-325 caracteres y un largo 390-455. Cuéntalos con código, no a ojo.
- **Título:** menos de 70 caracteres, centrado en el dolor o la curiosidad. Sin "Voz: elevenlabs.io".

Ejemplos de título:

- Mal: "Test de Yergason". Bien: "Gira la mano así: si te duele aquí, mira tu bíceps".
- Mal: "La lesión de X, explicada". Bien: "Tenía tres Balones de Oro y le retiró un tobillo".

### Rigor

- Una prueba casera orienta, no diagnostica. No prometas curas.
- No propongas en casa maniobras con riesgo, como la aprehensión de hombro o las pruebas forzadas de cuello y de ligamentos.
- Añade cuándo acudir a un profesional si hay señales de alarma: golpe fuerte, deformidad, pérdida de fuerza o sensibilidad, dolor nocturno intenso.
- En deportistas, busca la noticia y anota fuente y fecha. Usa solo lo que haya comunicado el club o un medio fiable: no diagnostiques ni inventes plazos.
- En mitos y curiosidades, comprueba el dato con una fuente. Si no lo puedes confirmar, cambia de tema.

## 5. Entrega

Guarda el resultado en `guiones/AAAA-MM-DD.md`, con la fecha del lunes de esa semana. La carpeta no se sube a git. Empieza con 3 líneas: qué funcionó, qué no y qué cambias esta semana.

Después, cada guion así:

```
### 1. Lunes 13:00 · Dolor cotidiano · Rodilla · Corto
**Título:** …
**En pantalla (segundo 0):** texto de 3 a 6 palabras
**Voz:** …
**Imágenes:** 3 a 5 escenas del personaje 3D, una por línea
**Descripción:** 1 frase + pregunta + 3 a 5 hashtags
**Fuente:** enlace y fecha (deportistas, mitos y curiosidades)
```

Antes de entregar comprueba que hay 14 guiones, que las longitudes cumplen, que no hay más de 2 de hombro y que no se repiten temas.

En el chat da solo las 3 líneas, la lista de títulos y dónde está el archivo. Termina preguntando qué guiones aprueba o cambia.
