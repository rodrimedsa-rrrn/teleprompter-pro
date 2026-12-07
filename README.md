# Teleprompter Pro

Teleprompter profesional de alto rendimiento para grabar video desde el navegador, pensado para iPhone.

## Funciones

- Guiones extremadamente largos (hasta ~2 horas de lectura) sin perder fluidez.
- Control de velocidad, espejo horizontal/vertical, guía de lectura.
- Modo cámara con grabación de video y guardado directo a Fotos (Web Share API).
- Posición horizontal del texto ajustable, para leer cerca del lente de la cámara.
- **Auto-pausa por voz**: el texto avanza mientras hablas y se detiene solo si haces silencio.
- Instalable como app (PWA): manifest, íconos propios y funcionamiento offline.

## Desarrollo local

```bash
python -m http.server 8080
```

Luego abre `http://localhost:8080`.

## Despliegue

Conectado a Vercel vía GitHub: cada push a `main` dispara un despliegue de producción automático.
