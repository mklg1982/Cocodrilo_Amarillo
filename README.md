# CocodriloAmarillo - Core API

## Loader

El módulo `Loader` centraliza el acceso a los recursos de la aplicación.

Su objetivo es evitar rutas relativas repartidas por el proyecto y facilitar el empaquetado posterior con PyInstaller.

Ejemplo:

```python
from core.loader import Loader
```

---

## Métodos disponibles

### `Loader.root()`

Devuelve la carpeta raíz de la aplicación.

```python
root = Loader.root()

print(root)
```

Ejemplo de resultado:

```
/home/usuario/CocodriloAmarillo
```

---

### `Loader.resource(*parts)`

Acceso genérico a cualquier recurso.

Devuelve un objeto `Path`.

```python
archivo = Loader.resource(
    "datos",
    "config.json"
)
```

Ejemplo:

```python
if archivo.exists():
    print("Existe")
```

---

### `Loader.image(filename)`

Devuelve la ruta completa de una imagen.

La carpeta utilizada es:

```
imagenes/
```

Ejemplo:

```python
Image:
    source: Loader.image("logo.png")
```

Resultado:

```
CocodriloAmarillo/imagenes/logo.png
```

---

### `Loader.kv(filename)`

Devuelve la ruta completa de un archivo KV.

La carpeta utilizada es:

```
kv/
```

Ejemplo:

```python
from kivy.lang import Builder

Builder.load_file(
    Loader.kv("principal.kv")
)
```

---

### `Loader.language(filename)`

Devuelve la ruta de un archivo de idioma.

La carpeta utilizada es:

```
idiomas/
```

Ejemplo:

```python
archivo = Loader.language(
    "es_ES.json"
)
```

También acepta:

```python
Loader.language("es_ES")
```

añadiendo automáticamente la extensión `.json`.

---

# Translator

El traductor está disponible mediante el objeto global:

```python
from core.translator import tr
```

La API principal es:

```python
tr("clave")
```

Ejemplo:

```python
texto = tr("button.ok")
```

Resultado:

```
Aceptar
```

---

# Uso desde KV

En los archivos `.kv`:

```kv
#:import tr core.translator.tr
```

Después:

```kv
Button:
    text: tr("button.ok")
```

---

# Métodos disponibles

## `tr(key)`

Obtiene una traducción.

Ejemplo:

```python
tr("menu.file")
```

Busca:

```json
{
    "menu": {
        "file": "Archivo"
    }
}
```

---

## `tr(key, parámetros)`

Permite textos dinámicos.

Archivo JSON:

```json
{
    "hello": {
        "user": "Hola {name}"
    }
}
```

Código:

```python
tr(
    "hello.user",
    name="Antonio"
)
```

Resultado:

```
Hola Antonio
```

---

## `tr.language`

Consulta el idioma actual.

Ejemplo:

```python
print(
    tr.language
)
```

Resultado:

```
es_ES
```

---

## `tr.set_language(language)`

Cambia manualmente el idioma.

Ejemplo:

```python
tr.set_language(
    "ca_ES"
)
```

---

## `tr.available_languages()`

Devuelve los idiomas disponibles.

Ejemplo:

```python
idiomas = tr.available_languages()

print(idiomas)
```

Resultado:

```python
[
    "ca_ES",
    "en_US",
    "es_ES"
]
```

---

## `tr.reload()`

Fuerza la recarga de los archivos de idioma.

Ejemplo:

```python
tr.reload()
```

Útil si los JSON cambian durante la ejecución.

---

# Estructura recomendada

```
CocodriloAmarillo/

├── core/
│   ├── loader.py
│   ├── translator.py
│   └── i18n.py
│
├── imagenes/
│   └── logo.png
│
├── idiomas/
│   ├── es_ES.json
│   ├── ca_ES.json
│   └── en_US.json
│
├── kv/
│   └── principal.kv
│
└── main.py
```

---

# Filosofía del diseño

La aplicación no debe conocer dónde están físicamente sus recursos.

Incorrecto:

```python
"imagenes/logo.png"
```

Correcto:

```python
Loader.image(
    "logo.png"
)
```

La aplicación tampoco debe conocer qué idioma está cargado.

Incorrecto:

```python
if idioma == "es":
    texto = "Aceptar"
```

Correcto:

```python
tr("button.ok")
```

Así CocodriloAmarillo queda preparado para:

* Linux
* Windows
* PyInstaller one-file
* múltiples idiomas
* ampliaciones futuras
