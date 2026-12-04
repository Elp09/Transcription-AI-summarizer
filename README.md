## Transcripción de audio (texto plano)

Se implementa el endpoint de transcripción de audio a texto junto con su flujo base:

- Carga del modelo en el arranque del servidor (`lifespan`).
- Dependencia de validación de archivos de audio (extensión, archivo vacío y tamaño máximo).
- Servicio de transcripción, manejo de archivos temporales y organización por módulos/rutas.

### Pendiente

Configurar el logger para que se visualice o guarde logs de bajo nível
