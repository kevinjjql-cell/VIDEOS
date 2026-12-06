# Datos que engañan — guía de producción

Canal de vídeos cortos (TikTok, Instagram Reels, YouTube Shorts) en español sobre curiosidades
estadísticas, paradojas y mitos desmentidos con números. Mascota: "Dato", la bolita azul con gafas.

## Reglas que no se rompen
- **Estética fija**: la de `ejemplos/paradoja_cumpleanos.py` (fondo crema con puntos, contornos negros
  gruesos, pegatinas de colores con sombra, mascota Dato, barra de progreso coral, cabecera
  "DATOS QUE ENGAÑAN"). No cambiar paleta, fuentes, mascota ni marco. Solo cambian las escenas.
- **Datos verificados**: cada cifra confirmada en al menos 2 fuentes fiables (INE, Eurostat, OMS,
  Our World in Data, estudios revisados, organismos oficiales) o calculada con código. Si no se puede
  confirmar, se descarta el tema. Nunca inventar cifras. La fuente (o el cálculo) aparece en la última escena.
- **No repetir temas**: consultar `historial.md`.
- **Duración**: 30-45 s. Vertical 1080x1920, 30 fps.
- **Voz**: ElevenLabs, voz Liam (ver `motor/tts.py`). Plan gratis ≈ 10.000 caracteres/mes:
  guion de 550-700 caracteres por vídeo. Antes de generar, comprobar el saldo:
  `curl -s -H "xi-api-key: $ELEVENLABS_API_KEY" https://api.elevenlabs.io/v1/user/subscription`
  (character_limit - character_count). Si no llega, no publicar y avisar.
- **Números en el guion escritos con letras** ("veintitrés", "cincuenta por ciento") para que la voz los lea bien.

## Forma rápida (recomendada): motor de plantillas
`motor/video.py` contiene toda la estética y plantillas de escena: `hook`, `intuition`, `bignum`,
`bars`, `cards`, `chips`, `cta` (ver docstrings). Un vídeo es un archivo corto `scripts/AAAA-MM-DD-slug.py`
con `NARR` (un texto por escena) y `SCENES` (plantillas o funciones propias `f(c, t, tk)`).
Ejemplos: cualquiera de `scripts/2026-12-07-*.py`.
- Fotogramas de prueba: `python3 motor/video.py scripts/X.py stills /tmp/v` → mirar `/tmp/v/sheet.png`.
- Ojo: la fuente de títulos (Archivo Black) no tiene superíndices (⁴⁷); usarlos solo en textos
  de Montserrat (pies de fuente, tarjetas) o dibujarlos aparte como en `scripts/2026-12-07-baraja.py`.
- Producción completa (voz + tiempos + render + montaje en `videos/`):
  `ELEVENLABS_API_KEY=... bash motor/producir.sh scripts/X.py`
Luego seguir desde el paso 9.

## Pasos para un vídeo nuevo (forma manual)
1. Elegir tema (paradojas, probabilidades cotidianas, promedios engañosos, mitos con números,
   sesgo de supervivencia, falacia del jugador, Simpson, Monty Hall, falsos positivos, etc.).
2. Verificar los datos (búsqueda web + cálculo en código cuando aplique).
3. Copiar `ejemplos/paradoja_cumpleanos.py` a `scripts/AAAA-MM-DD-slug.py` y reescribir SOLO:
   `NARR` (un texto por escena, 5-7 escenas), `DUR` (aprox.) y las funciones de escena `s1..sN`
   + la lista `SCENES`. Reutilizar los ayudantes (`sticker`, `bubble`, `starburst`, `mascot`,
   `text_c`, `rich_c`, gráficos) para mantener el estilo. Dato aparece en todas las escenas.
4. Dibujar fotogramas de prueba y mirarlos antes del render completo:
   `python3 scripts/X.py stills /tmp/v` (ajustar los tiempos de `stills` a cada escena).
5. Voz: `python3 motor/tts.py scripts/X.py /tmp/v/voz`
6. Tiempos y boca: `python3 motor/build_audio.py /tmp/v/voz /tmp/v/narracion.wav /tmp/v/timing.json`
7. Render: `python3 scripts/X.py full /tmp/v /tmp/v/timing.json`
8. Montaje final:
   `ffmpeg -i /tmp/v/video_only.mp4 -i /tmp/v/narracion.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -ar 44100 -ac 2 -shortest -movflags +faststart videos/AAAA-MM-DD-slug.mp4`
9. Revisar un par de fotogramas del vídeo final. Commit y push a `main`.
10. Enlace directo: `https://raw.githubusercontent.com/kevinjjql-cell/VIDEOS/main/videos/AAAA-MM-DD-slug.mp4`
    (comprobar con `curl -sI` que devuelve 200 antes de usarlo).
11. Buffer (organización "My organization"): una publicación por canal, `schedulingType: automatic`,
    `mode: customScheduled`, a las 19:30 hora de Madrid del mismo día.
    - TikTok `6b14381e8541f09ecb581d32`: metadata.tiktok {title, isAiGenerated: true}
    - Instagram `6b1437dc8541f09ecb58196d`: metadata.instagram {type: reel, shouldShareToFeed: true, isAiGenerated: true}
    - YouTube `6b1437ef8541f09ecb581a92`: metadata.youtube {type: short, title (≤100 car.), categoryId: "27", isAiGenerated: true, madeForKids: false}
    - Textos distintos por red, guardados en `publicaciones/AAAA-MM-DD-slug.md`
      (modelo: `publicaciones/2026-12-06-paradoja-cumpleanos.md`):
      - TikTok: título gancho (≤70 car.) + pregunta gancho, el dato clave con cifras, la explicación
        en 1-2 frases, pregunta para comentarios, fuente, "Voz: ElevenLabs", 4-5 hashtags.
      - Instagram: algo más largo y explicativo, invitación a guardar/comentar, fuente,
        "Voz: ElevenLabs", 5-7 hashtags.
      - YouTube: título con palabra clave + "#shorts" (≤100 car.); descripción completa con las cifras,
        el porqué, la fuente o fórmula, invitación a suscribirse, "Voz: ElevenLabs", 4-5 hashtags.
      - Tono cercano y en español de España, emojis con moderación, cifras idénticas a las del vídeo,
        nada de clickbait falso ni promesas que el vídeo no cumple.
12. Añadir línea a `historial.md` (fecha, tema, fuentes, archivo) y hacer push.
