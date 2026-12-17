# Proyecto Final – Python Avanzado

**Desarrollo de una aplicación web con Flask**

- **Modalidad:** Individual
- **Tipo de evaluación:** Proyecto práctico y defensa individual
- **Puntuación:** 100 puntos (proyecto) (10% de la nota de la materia)
- **Fecha de entrega:** 19 de diciembre de 2026 a las 23:00

## 1. Objetivo

Desarrollar una aplicación web utilizando Python y Flask, orientada a resolver una necesidad de gestión de información de cualquier ámbito.

El estudiante tendrá libertad para elegir la temática de su proyecto, siempre que cumpla con los requisitos funcionales y técnicos establecidos en esta consigna.

## 2. Requisitos funcionales

La aplicación deberá implementar como mínimo:

- **Autenticación:** inicio de sesión mediante usuario y contraseña. Las contraseñas deberán almacenarse utilizando mecanismos de hash.
- **Gestión de información:** administrar al menos tres entidades relacionadas entre sí mediante claves primarias y foráneas.
- **Operaciones CRUD:** implementar las operaciones de registro, consulta, modificación y eliminación de información para las entidades para las que sea necesaria.
- **Formularios:** utilizar formularios HTML para el ingreso y modificación de información, incluyendo validaciones.
- **Búsquedas y filtros:** permitir localizar registros mediante criterios de búsqueda.
- **Interfaz web:** desarrollar una interfaz utilizando HTML, Bootstrap y plantillas Jinja2.

## 3. Requisitos técnicos

El proyecto deberá cumplir con las siguientes condiciones:

- Utilizar Python y Flask como tecnologías principales.
- Utilizar SQLAlchemy ORM para la conexión y manipulación de la base de datos (pueden usar cualquier motor de su preferencia).
- Organizar las rutas utilizando Blueprints.
- Separar las responsabilidades de presentación, lógica de negocio y acceso a datos.
- Utilizar variables de entorno para configuraciones sensibles.
- Implementar manejo de excepciones y validaciones.
- Mantener una estructura organizada de carpetas y archivos.
- Utilizar Git para el control de versiones.
- Incluir los archivos necesarios para instalar y ejecutar el proyecto.

## 4. Temática del proyecto

La temática es libre. El estudiante podrá desarrollar un sistema relacionado con cualquier ámbito, por ejemplo:

- Gestión educativa.
- Administración de inventarios.
- Gestión de servicios.
- Administración de turnos.
- Gestión de eventos.
- Gestión deportiva.
- Sistemas de reservas.
- Seguimiento de proyectos.
- Gestión de recursos.
- Registro y seguimiento de incidencias.

Se podrán proponer otras temáticas, siempre que permitan cumplir con los requisitos establecidos.

## 5. Entregables

El estudiante deberá presentar:

- Código fuente completo del proyecto.
- Script SQL o mecanismo de inicialización de la base de datos.
- Archivo `requirements.txt` con las dependencias utilizadas.
- Archivo `.env.example` con las variables de configuración necesarias, sin incluir credenciales reales.
- Informe técnico breve que incluya:
  - Descripción del problema que busca resolver.
  - Objetivos del sistema.
  - Descripción de las funcionalidades.
  - Modelo de datos y relaciones entre entidades.
  - Tecnologías y herramientas utilizadas.

## 6. Criterios de evaluación

Evaluación práctica: 100 puntos

| Criterio | Puntaje |
| --- | ---: |
| Funcionamiento general y cumplimiento de requisitos | 15 |
| Modelado de datos y utilización de SQLAlchemy ORM | 15 |
| Implementación de operaciones CRUD y relaciones | 20 |
| Utilización de Flask, Blueprints y Jinja2 | 10 |
| Autenticación y validaciones | 10 |
| Organización del código y manejo de errores | 15 |
| Configuración y ejecución del proyecto | 10 |
| **Total** | **100** |

Se evaluará:

- Conocimiento de la arquitectura y estructura del proyecto.
- Capacidad para explicar las funcionalidades implementadas.
- Comprensión del modelo de datos y las relaciones.
- Capacidad para realizar modificaciones o resolver situaciones durante la demostración.

## 7. Consideraciones generales

- El proyecto debe ser de elaboración individual.
- Se valorará la claridad, organización y calidad del código.
- El sistema deberá encontrarse operativo al momento de la presentación.
- Se deberá respetar la integridad académica y citar las fuentes externas utilizadas.
