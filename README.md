# Mamitas Puebla Analytics Dashboard

Aplicación dashboard académico para una empresa ficticia de entretenimiento nocturno para adultos.

## Estructura del proyecto

- `app.py` - Backend Flask que sirve el dashboard y gestiona la configuración de embeds.
- `requirements.txt` - Dependencias del proyecto.
- `README.md` - Instrucciones de instalación y uso.
- `sample_data.csv` - Datos ficticios diarios en formato CSV.
- `sample_data.json` - Datos ficticios estructurados en JSON.
- `datawrapper_links.json` - URLs de embeds de Datawrapper.
- `templates/dashboard.html` - Plantilla principal del dashboard.
- `static/css/style.css` - Estilos modernos del dashboard.
- `static/js/app.js` - Interactividad, modal de configuración y responsive.

## Requisitos

- Python 3.10+ o superior
- pip instalado

## Instalación

1. Abrir terminal en la carpeta del proyecto.
2. Crear un entorno virtual (recomendado):
   ```bash
   python -m venv venv
   ```
3. Activar el entorno virtual:
   - Windows:
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   - Linux / macOS:
     ```bash
     source venv/bin/activate
     ```
4. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```

## Ejecución local

1. Ejecutar la aplicación:
   ```bash
   python app.py
   ```
2. Abrir el navegador en:
   ```text
   http://127.0.0.1:5000
   ```

## Configurar Datawrapper

1. Crear gráficos en Datawrapper usando tus datos ficticios.
2. Copiar el enlace oficial del iframe público de cada gráfico.
3. Abrir el dashboard en el navegador.
4. Si los enlaces son placeholders, el dashboard muestra un modal para pegarlos.
5. También puedes editar directamente `datawrapper_links.json` con tus URLs.

## Embeds de Datawrapper

El dashboard utiliza iframes oficiales de Datawrapper para mostrar gráficos en tiempo real.
Si los datos cambian en Datawrapper, el sitio reflejará la actualización automáticamente sin modificar el HTML.

### Enlaces que debes reemplazar

- `daily_revenue`
- `customer_trend`
- `service_mix`
- `peak_heatmap`

## Actualizar datos

- Para modificar los datos de ejemplo, edita `sample_data.json`.
- Las métricas principales del dashboard se calculan automáticamente desde ese archivo.
- Para usar un CSV o una fuente nueva, puedes ampliar `app.py` para cargar y transformar datos.

## Cómo funciona

- `app.py` carga datos desde `sample_data.json`.
- El template `dashboard.html` renderiza KPIs, tarjetas y embeds.
- `static/js/app.js` gestiona el modal de configuración de enlaces de Datawrapper.
- `datawrapper_links.json` contiene las URLs de los iframe y puede actualizarse desde el navegador.

## Despliegue local

- Asegúrate de activar el entorno virtual.
- Ejecuta `python app.py`.
- Accede en `http://127.0.0.1:5000`.

## Notas

- El proyecto está diseñado como una aplicación de dashboard administrativo profesional.
- Todos los datos son ficticios pero coherentes para análisis financiero y operativo.
- Si deseas integrar datos reales, reemplaza el contenido de `sample_data.json` y los embeds de Datawrapper.
