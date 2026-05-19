# Valheim - Limpiador de Servidores Recientes

Aplicación gráfica creada en **Python + Tkinter** para limpiar, respaldar, eliminar o restaurar el archivo local donde **Valheim** guarda la lista de servidores recientes.

Este proyecto está pensado para usuarios que quieren limpiar la lista de servidores recientes de Valheim sin tener que buscar manualmente el archivo dentro de Windows.

---

## Captura de pantalla

![Captura 0](https://github.com/Azzlaer/Panel_Valheim_Recents/blob/main/captura001.png?raw=true)


## ¿Qué hace este programa?

El programa abre una ventana gráfica que permite administrar el archivo:

```txt
serverlist_local
```

Este archivo normalmente se encuentra en:

```txt
C:\Users\TU_USUARIO\AppData\LocalLow\IronGate\Valheim\serverlist_local
```

En ese archivo, Valheim guarda información local relacionada con los servidores recientes que aparecen dentro del juego.

Con esta herramienta puedes:

- Ver si el archivo existe.
- Ver el tamaño actual del archivo.
- Crear una copia de seguridad.
- Vaciar el archivo sin eliminarlo.
- Eliminar el archivo completo.
- Restaurar una copia de seguridad anterior.
- Elegir manualmente otra ruta si el archivo está en una ubicación diferente.

---

## ¿Para qué sirve?

Sirve principalmente para limpiar la lista de servidores recientes de Valheim.

Esto puede ser útil si:

- Tienes servidores antiguos en la lista.
- Quieres borrar servidores guardados localmente.
- Valheim muestra servidores recientes incorrectos.
- Quieres hacer una limpieza segura sin tocar archivos manualmente.
- Quieres respaldar el archivo antes de modificarlo.

---

## Requisitos

Para usar el script necesitas:

- Windows.
- Python 3 instalado.
- Valheim instalado al menos una vez en el equipo.
- El módulo `tkinter`, que normalmente ya viene incluido con Python en Windows.

No necesita instalar librerías externas.

El programa usa módulos estándar de Python:

```python
os
shutil
tkinter
pathlib
```

---

## Archivos importantes

### Archivo principal de Valheim

```txt
serverlist_local
```

Es el archivo que el programa modifica.

### Archivo de backup

```txt
serverlist_local.bak
```

Es una copia de seguridad creada por el programa antes de vaciar o eliminar el archivo original.

Ruta por defecto del backup:

```txt
C:\Users\TU_USUARIO\AppData\LocalLow\IronGate\Valheim\serverlist_local.bak
```

---

## Cómo ejecutar el programa

Guarda el código en un archivo, por ejemplo:

```txt
valheim_recent_cleaner.py
```

Luego abre una consola en la carpeta donde guardaste el archivo y ejecuta:

```bash
python valheim_recent_cleaner.py
```

También puedes hacer doble clic sobre el archivo `.py` si Windows tiene Python correctamente asociado.

---

## Explicación de la interfaz

Al abrir el programa verás una ventana llamada:

```txt
Valheim - Limpiador de servidores recientes
```

La interfaz contiene varias secciones.

---

## Campo: Archivo objetivo

Este campo muestra la ruta del archivo `serverlist_local`.

Por defecto apunta a:

```txt
AppData\LocalLow\IronGate\Valheim\serverlist_local
```

Este es el archivo que Valheim usa para guardar la lista local de servidores recientes.

### Botón `Buscar...`

Permite seleccionar manualmente otro archivo `serverlist_local` si el programa no lo encuentra automáticamente o si quieres usar una ruta diferente.

---

## Campo: Backup

Este campo muestra dónde se guardará la copia de seguridad.

Por defecto usa:

```txt
serverlist_local.bak
```

### Botón `Guardar como...`

Permite elegir otra ubicación o nombre para guardar el backup.

---

## Campo: Tamaño actual

Muestra el tamaño actual del archivo en bytes.

Ejemplo:

```txt
128 bytes
```

Si muestra:

```txt
No existe
```

significa que el programa no encontró el archivo en la ruta configurada.

---

## Botones principales

### Refrescar info

Actualiza la información del archivo.

Sirve para comprobar si el archivo existe y ver su tamaño actual.

---

### Crear backup

Crea una copia de seguridad manual del archivo `serverlist_local`.

Es recomendable usar este botón antes de modificar cualquier cosa.

El programa copia el archivo original hacia la ruta configurada en el campo **Backup**.

---

### Vaciar archivo

Vacía el contenido del archivo `serverlist_local`, pero no elimina el archivo.

Antes de vaciarlo, el programa crea automáticamente un backup.

Esto es útil si quieres limpiar la lista de servidores recientes manteniendo el archivo original creado.

El archivo queda con tamaño:

```txt
0 bytes
```

---

### Eliminar archivo

Elimina completamente el archivo `serverlist_local`.

Antes de eliminarlo, el programa crea automáticamente un backup.

Valheim debería volver a generar el archivo cuando lo necesite.

Usa esta opción con cuidado.

---

### Restaurar backup

Restaura el archivo desde la copia de seguridad configurada.

Esto permite volver al estado anterior si vaciaste o eliminaste el archivo por error.

---

## Consola de registro dentro del programa

La parte inferior de la ventana muestra una especie de consola interna.

Ahí se registran mensajes como:

```txt
[INFO] Archivo encontrado
[OK] Backup creado
[OK] Archivo vaciado
[ERROR] Error al restaurar
[WARN] No existe el archivo
```

Esto ayuda a entender qué está haciendo el programa en cada momento.

---

## Flujo recomendado para usuarios novatos

Se recomienda usar el programa de esta manera:

1. Abrir el programa.
2. Presionar **Refrescar info**.
3. Verificar que el archivo fue encontrado.
4. Presionar **Crear backup**.
5. Presionar **Vaciar archivo**.
6. Abrir Valheim y comprobar si la lista de servidores recientes fue limpiada.

Si algo sale mal, puedes volver al programa y usar:

```txt
Restaurar backup
```

---

## Seguridad del programa

El programa está diseñado para ser seguro porque:

- No modifica archivos del juego directamente.
- Solo trabaja sobre el archivo local `serverlist_local`.
- Crea backup automático antes de vaciar o eliminar.
- Pide confirmación antes de acciones importantes.
- Permite restaurar el backup.

Aun así, siempre es recomendable cerrar Valheim antes de usar esta herramienta.

---

## Recomendaciones importantes

Antes de usar el programa:

- Cierra Valheim.
- Crea un backup manual con el botón **Crear backup**.
- No elimines archivos si no estás seguro.
- Usa primero la opción **Vaciar archivo** antes que **Eliminar archivo**.

La opción más segura es:

```txt
Vaciar archivo
```

La opción más agresiva es:

```txt
Eliminar archivo
```

---

## Explicación técnica simple

El código usa `pathlib` para manejar rutas de archivos en Windows.

También usa `shutil.copy2()` para crear backups conservando metadatos del archivo original.

La interfaz gráfica está hecha con `tkinter` y `ttk`.

Cuando el usuario presiona un botón, el programa ejecuta una función:

- `refresh_info()` revisa si el archivo existe.
- `create_backup()` crea una copia de seguridad.
- `clear_file()` vacía el archivo.
- `delete_file()` elimina el archivo.
- `restore_backup()` restaura el archivo desde el backup.
- `ensure_backup()` crea un backup automático antes de acciones peligrosas.

---

## Posibles errores y soluciones

### El programa dice que el archivo no existe

Puede pasar si Valheim nunca creó el archivo o si está en otra ruta.

Solución:

1. Abre Valheim una vez.
2. Entra a la sección de servidores.
3. Cierra Valheim.
4. Vuelve a abrir el programa.
5. Presiona **Refrescar info**.

También puedes usar el botón **Buscar...** para seleccionar manualmente el archivo.

---

### No se puede crear el backup

Puede pasar si no tienes permisos de escritura en la carpeta seleccionada.

Solución:

- Elige otra ruta para guardar el backup.
- Ejecuta el programa como administrador si fuera necesario.

---

### No se puede restaurar el backup

Puede pasar si el archivo `.bak` fue movido, eliminado o la ruta está mal configurada.

Solución:

- Verifica la ruta del backup.
- Usa el botón **Guardar como...** para seleccionar el archivo correcto.

---

## Estructura sugerida del proyecto

Puedes organizar el proyecto de esta manera:

```txt
ValheimRecentCleaner/
│
├── valheim_recent_cleaner.py
├── README.md
└── backups/
```

---

## Nombre sugerido del proyecto

```txt
Valheim Recent Cleaner
```

También podrías usar un nombre más personalizado:

```txt
Valheim ServerList Cleaner
```

---

## Licencia sugerida

Puedes publicar este proyecto con licencia MIT si quieres compartirlo libremente en GitHub.

Ejemplo:

```txt
MIT License
```

---

## Créditos

Proyecto creado por:

```txt
ChatGPT OpenAI y Azzlaer para LatinBattle.com
```

---

## Nota final

Esta herramienta no modifica servidores reales ni archivos críticos del servidor.

Solo administra el archivo local de servidores recientes guardado por Valheim en el equipo del usuario.

Úsala con Valheim cerrado y siempre mantén un backup antes de hacer cambios.
