# Servicio de colas de mensajes

**Versión:** 2.1
**Estado:** borrador

## Alcance

Este documento describe el servicio de colas de la plataforma de pagos. El
servicio admite 1 048 576 conexiones. La cuota de cada cliente es de 65 536
mensajes. El umbral de alerta es 0,75. El uso máximo del disco es 25 %.

## Requisitos

El cliente DEBE autenticarse con `mTLS` antes de publicar. El servidor NO DEBE
reintentar un mensaje rechazado. El operador DEBERÍA revisar la cola de errores
cada día. Los requisitos de todos los entornos son REQ-4, REQ-7 y REQ-9.

Véase la sección 4 y el anexo II. Se aplican la norma UNE-EN ISO 9001:2015, el
Real Decreto 2032/2009 y el Reglamento (UE) 2016/679.

## Calendario

La revisión se hizo el 3 de marzo de 2026. La migración está prevista para
marzo de 2026 y el corte para el 30/06/2026.

Pulse "Guardar cambios" antes de cerrar la consola.

```
cola publicar --reintentos 3
```
