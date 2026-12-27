# skill-de-automatizacion-de-videos

Herramientas para seguir y mejorar los videos de Fisiosportj.a.

## `panel/`
Panel de estadísticas de TikTok, Facebook y YouTube (últimos 28 días).

- `index.html`: la página del panel.
- `build.py`: genera los JSON de la página y de las consultas a Windsor.ai. Se ejecuta desde la carpeta: `cd panel && python3 build.py`.

Los datos se piden a Windsor.ai al abrir el panel; aquí no se guarda ninguno.

## `competidores/`
Comparación de Shorts con otros canales, usando las páginas públicas de YouTube. Necesita Python 3 y `curl`.

- `buscar_canales.py`: busca canales de fisioterapia deportiva con Shorts que funcionan.
- `comparar_canales.py`: vistas medianas, mejores y peores Shorts de cada canal. La lista de canales está en la variable `C`.
- `youtube.py`: funciones comunes.

## Skill `guiones-semanales`
Está en `.claude/skills/guiones-semanales/`. Mira los resultados recientes y propone los 14 guiones de la semana, solo en texto. En Claude Code, con este repositorio abierto, escribe `/guiones-semanales` o pide "los guiones de esta semana". Necesita el conector Windsor.ai for Social Media.

Los guiones se guardan en `guiones/`, que no se sube al repositorio.
