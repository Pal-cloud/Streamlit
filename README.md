# 📊 Dashboard Streamlit - Proyecto del Grupo

Una aplicación web dinámica desarrollada con **Streamlit** que proporciona un dashboard interactivo para visualizar y gestionar datos de participantes. Este proyecto demuestra visualización de datos, manejo de formularios y actualizaciones en tiempo real en una interfaz amigable.

## 🚀 Características

- **📈 Visualización de Datos**: Gráficos interactivos mostrando distribución de participantes por país, edad, preferencias musicales y más
- **📝 Formularios Dinámicos**: Añadir nuevos participantes a través de un formulario lateral con validación
- **🔄 Actualizaciones en Tiempo Real**: Los datos se guardan en CSV y se actualizan automáticamente
- **🔍 Capacidades de Filtrado**: Filtrar datos por país con actualizaciones dinámicas de gráficos
- **📱 Diseño Responsivo**: Layout limpio y organizado con pestañas para diferentes funcionalidades

## 🛠️ Stack Tecnológico

- **Streamlit**: Framework web para aplicaciones de datos
- **Pandas**: Manipulación y análisis de datos
- **Altair**: Visualización estadística de datos
- **Python**: Lenguaje de programación principal

## 📁 Estructura del Proyecto

```
Streamlit/
├── mini_app.py          # Aplicación principal de Streamlit
├── datos.csv            # Almacenamiento de datos de participantes
├── README.md            # Documentación del proyecto
├── .gitignore          # Reglas de Git ignore
└── requirements.txt     # Dependencias de Python (si es necesario)
```

## 🚦 Primeros Pasos

### Prerequisitos

- Python 3.7 o superior
- Gestor de paquetes pip

### Instalación

1. **Clonar el repositorio**
   ```bash
   git clone https://github.com/tuusuario/streamlit-dashboard.git
   cd streamlit-dashboard
   ```

2. **Instalar dependencias**
   ```bash
   pip install streamlit pandas altair
   ```

3. **Ejecutar la aplicación**
   ```bash
   streamlit run mini_app.py
   ```

4. **Abrir tu navegador**
   - La aplicación se abrirá automáticamente en `http://localhost:8501`

## 📊 Secciones del Dashboard

### 1. **Pestaña Datos**
- Tabla completa de datos de participantes
- Interfaz ordenable y buscable
- Visualización de datos en tiempo real

### 2. **Pestaña Gráficos**
- **Participantes por País**: Gráfico de barras con distribución por país
- **Distribución de Edades**: Histograma mostrando rangos de edad
- **Preferencias Musicales**: Visualización de popularidad de géneros

### 3. **Pestaña Filtros**
- Filtrado por país
- Actualizaciones dinámicas de gráficos basadas en selección
- Tablas de datos filtradas

## 💡 Uso

### Añadir Nuevos Participantes

1. Usa el formulario lateral para introducir información del participante
2. Completa todos los campos requeridos:
   - Nombre
   - País
   - Edad
   - Conocimiento de programación
   - Preferencia de género musical
   - Sexo
   - Especialización en IA
3. Haz clic en "Guardar" para almacenar los datos
4. El dashboard se actualiza automáticamente

### Visualizar Analíticas

- Navega por las pestañas para ver diferentes visualizaciones
- Usa el filtro de país para analizar regiones específicas
- Pasa el cursor sobre los gráficos para ver tooltips detallados

## 🎯 Casos de Uso

- **Gestión de Equipos**: Seguimiento de demografía y habilidades de miembros del equipo
- **Análisis de Encuestas**: Visualizar respuestas y patrones de encuestas
- **Proyectos Educativos**: Aprender visualización de datos y desarrollo de aplicaciones web
- **Entrada de Datos**: Interfaz rápida y fácil para recolección de datos

## 🔧 Personalización

La aplicación es fácilmente personalizable:

- **Añadir nuevos campos**: Modificar el formulario en la sección lateral
- **Nuevas visualizaciones**: Añadir gráficos en la pestaña de gráficos
- **Estilización**: Personalizar colores y layout
- **Validación de datos**: Mejorar reglas de validación del formulario

## 📋 Estructura de Datos

El archivo CSV contiene las siguientes columnas:
- `Nombre`: Nombre del participante
- `Pais`: País de origen
- `Edad`: Edad
- `Programa`: Conocimiento de programación (Si/No)
- `GeneroMusical`: Preferencia de género musical
- `Sexo`: Sexo
- `EspecializacionIA`: Área de especialización en IA

## 🤝 Contribuir

1. Haz fork del proyecto
2. Crea tu rama de características (`git checkout -b feature/CaracteristicaIncreible`)
3. Confirma tus cambios (`git commit -m 'Añadir alguna CaracteristicaIncreible'`)
4. Empuja a la rama (`git push origin feature/CaracteristicaIncreible`)
5. Abre un Pull Request

## 📝 Licencia

Este proyecto es de código abierto y está disponible bajo la [Licencia MIT](LICENSE).

## 🙋‍♂️ Soporte

Si tienes alguna pregunta o necesitas ayuda para empezar, siéntete libre de abrir un issue o contactar al mantenedor del proyecto.

---

**Construido con ❤️ usando Streamlit**
