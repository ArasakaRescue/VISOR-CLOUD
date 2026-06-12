# VISOR CLOUD

Herramienta desarrollada en Python que permite monitorear canales de Telegram en tiempo real, detectar archivos `.txt`, filtrar contenido mediante palabras clave y enviar automáticamente los resultados a un chat privado.

---

## Características

* Monitoreo en tiempo real de canales de Telegram
* Detección automática de archivos `.txt`
* Filtrado de contenido mediante palabras clave configurables
* Consolidación de resultados en un archivo local
* Envío automático de coincidencias a un chat privado
* Sistema de comandos interactivo en consola
* Compatible con entornos Linux, Windows y Termux (Android)

---

## Requisitos

* Python 3.8 o superior
* Cuenta de Telegram
* API ID y API HASH

---

## Obtener credenciales de Telegram

1. Acceder a: https://my.telegram.org
2. Iniciar sesión con el número de teléfono
3. Ir a "API development tools"
4. Crear una aplicación
5. Guardar:

   * `api_id`
   * `api_hash`

---

## Instalación en PC

### Clonar el repositorio

```bash
git clone <repositorio>
cd <repositorio>
```

### Instalar dependencias

```bash
pip install -r requirements.txt
```

### Configuración

Editar el archivo principal:

```python
API_ID = ...
API_HASH = "..."
PHONE = "+..."
CHAT_ID_DESTINO = ...
```

---

## Instalación en Termux (Android)

### Instalar Termux

https://f-droid.org/es/packages/com.termux/

### Preparar entorno

```bash
pkg update && pkg upgrade
pkg install python
pip install telethon
```

### Crear carpeta de trabajo

Ejemplo:

```
/storage/emulated/0/visor_cloud
```

### Acceder desde Termux

```bash
cd /storage/emulated/0/visor_cloud
```

### Colocar el script

Guardar el archivo como:

```
catamain.py
```

---

## Ejecución

```bash
python3 catamain.py
```

En la primera ejecución se solicitará:

* Número de teléfono
* Código de verificación de Telegram

---

## Configuración de canales

El sistema solo monitorea canales donde la cuenta esté suscrita.

Pasos:

1. Unirse a los canales desde Telegram
2. Obtener el ID del canal
3. Agregarlo mediante el comando:

```
add -1001234567890
```

---

## Comandos disponibles

```
add <channel_id>       Agregar canal
remove <channel_id>    Eliminar canal
list                   Listar canales activos
keywords a,b,c         Definir palabras clave
exit                   Finalizar ejecución
```

---

## Flujo de funcionamiento

1. El script escucha mensajes nuevos en canales
2. Detecta archivos `.txt`
3. Descarga el archivo
4. Filtra líneas según palabras clave
5. Guarda resultados en archivo local
6. Envía resultados al chat configurado

---

## Archivos generados

* `visor_cloud_resultados.txt`
* `visor_cloud_channels.txt`
* Archivo de sesión de Telegram

---

## Consideraciones

* Solo funciona en canales donde la cuenta esté unida
* Archivos grandes pueden afectar el rendimiento
* El monitoreo de múltiples canales incrementa el consumo de recursos
* Telegram puede aplicar limitaciones de uso

---

## Recomendaciones

* Iniciar con pocos canales
* Utilizar palabras clave específicas
* Ejecutar en entornos estables para uso prolongado

---

## Problemas comunes

**No se detectan archivos**
Verificar que el canal esté correctamente agregado

**No se envían resultados**
Verificar `CHAT_ID_DESTINO`

**Error de autenticación**
Revisar `API_ID` y `API_HASH`

---

## Uso en Android

* Puede consumir batería de forma significativa
* El sistema puede cerrar procesos en segundo plano
* Se recomienda mantener la aplicación activa

---

## Uso en producción

Para ejecución continua:

* Utilizar un servidor VPS
* Ejecutar en una máquina dedicada
* Evitar depender exclusivamente de dispositivos móviles

---

## Licencia

Uso educativo y experimental. El usuario es responsable del uso del software.

---
