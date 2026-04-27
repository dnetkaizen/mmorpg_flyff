# Investigación — Métodos descartados (Chrome Extension)

> Contexto: Antes de migrar al approach Python/ML, se intentaron múltiples métodos
> desde la Chrome Extension (JS) para leer datos del mob. Todos fallaron.
> Ver repo flyff_helper_dnk para el código.

---

## Por qué no funciona desde JS

Flyff Universe es un juego **WebGL + Emscripten/WASM**:
- Todo el estado del juego vive en memoria WASM (no accesible desde JS)
- No hay elementos HTML/DOM con datos de mobs
- WebSocket está encriptado con clave dentro del WASM
- `Module.HEAP8` no está expuesto en este build

---

## Métodos intentados y descartados

| Método | Resultado |
|---|---|
| Window globals scan | Solo infraestructura Emscripten (AL, JSEvents) |
| WebSocket intercept | Paquetes encriptados, ilegibles |
| WASM HEAP search | `Module.HEAP8` no expuesto |
| `Module.UTF8ToString` hook | WASM no usa esta función JS |
| `Module.platform_text_edited` | Solo para inputs de texto, no mobs |
| `CanvasRenderingContext2D.fillText` global | Nunca dispara — juego WebGL puro |
| Subclase `extends WebSocket` | Crashea el juego (pantalla negra) |

---

## Lo que SÍ funciona desde JS (Chrome Extension)

| Método | Estado |
|---|---|
| Radar espiral (cursor `curattack`) | ✅ Funciona — detecta mobs por cursor |
| MP bar detection (cyan RGB) | ✅ Funciona — ancla del panel del target |
| Name color classification | ✅ Parcial — blanco/amarillo/rojo |
| WebSocket connection detection | ✅ Funciona — URLs de servidores |

---

## Panel del target — estructura confirmada

```
Ubicación: TOP CENTER de pantalla (x=20-80%, y=0-14% canvas)
Estructura:
  [ Nombre mob ]   ← blanco=normal | amarillo=agresivo | ROJO=peligroso
  [ HP bar ]       ← roja/rosa (enemigos siempre rojo)
  [ MP bar ]       ← CYAN rgb(52,176,235) ← ancla de detección
```

**Servidores WebSocket detectados:**
- `wss://login-lb-universe.flyff.com/` — autenticación
- `wss://fwc-srv03-universe.flyff.com/` — servidor de juego

---

## Conclusión

El approach correcto es **Python + screen capture** desde fuera del browser.
No intentar leer datos desde dentro de la extensión JS.
