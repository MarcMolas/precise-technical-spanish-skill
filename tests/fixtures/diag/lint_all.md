# Servicio de pagos

## 1. Alcance

El servicio de pagos recibe las órdenes de transferencia de los clientes, comprueba el saldo disponible de la cuenta de origen, registra cada operación en el libro contable interno y envía una confirmación firmada al banco de destino antes de cerrar el ciclo diario de liquidación.

El cliente envía la orden y el servicio valida la firma y el registro guarda el evento y la cola avanza.

El nodo arranca. La cola se vacía. El disco gira. El panel cambia. La alarma suena.

Esto impide la conexión con el banco. El operador puede anular la orden. El servicio DEBE cifrar los datos y el operador debe revisar el registro. El proceso debe de tardar unos minutos. Hay que reiniciar el equipo después del corte.

El servicio responde enviando un aviso al cliente. Varios nodos fallan muy a menudo. Cabe destacar que el plazo es corto. El equipo realiza la validación del certificado.

El administrador abre el panel y revisa el mismo. Pulse el botón y/o la tecla. La configuración del módulo de copia de seguridad de la base de datos del cliente cambia. El proceso se ejecuta automáticamente y periódicamente.

¿Está activo el nodo? Compruebe el estado del nodo? La orden queda bloqueada!

El TPV envía los datos al SGC. Las APIs públicas devuelven JSON. El SGC registra la operación.

El límite es 1,5 MB por orden y el recargo es 2.75 euros. La cola admite 1.234 órdenes.

Los datos de la Sección 3 describen el formato. Más adelante se explica el cierre.

El servidor guarda los registros en disco. El servidor rota los registros cada noche. La factura mensual llega por correo.

El ordenador central sólo acepta un fichero por lote. La computadora de respaldo solo lee el archivo cuando el lote cierra.

La orden es validada por el servicio. Se recomienda revisar el saldo. El servicio está procesando la cola.

## 2. Glosario

El sistema de gestión de cobros (SGC) agrupa los pagos. La pasarela de cobro es el componente que recibe las órdenes. La plataforma de cobro rechaza las órdenes duplicadas.

## 3. Formato

El formato de la orden usa campos fijos.
