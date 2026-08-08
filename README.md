# 📊 Plataforma de Gestión de Inversiones

Aplicación web desarrollada con **Python y Django** orientada a la gestión y administración de inversiones para **clientes particulares y empresas**.

La plataforma permite administrar clientes, registrar y consultar activos financieros, gestionar operaciones sobre los activos y controlar el acceso de los usuarios mediante un sistema de autenticación.

---

## 🚀 Descripción del proyecto

Esta aplicación fue desarrollada como proyecto final utilizando **Django**, con el objetivo de crear una plataforma que permita centralizar la información relacionada con inversiones y clientes.

El sistema está pensado para ser utilizado por una empresa o plataforma dedicada a la gestión de inversiones, permitiendo administrar tanto la información de los clientes como los activos financieros disponibles.

Los usuarios pueden registrarse, iniciar sesión y administrar sus datos personales, mientras que desde el sistema se pueden gestionar los clientes y los diferentes activos de inversión.

---

## 🎯 Objetivos

Los principales objetivos de la aplicación son:

* Gestionar clientes particulares y empresas.
* Registrar y administrar activos financieros.
* Consultar información detallada de cada activo.
* Buscar y filtrar activos.
* Agregar nuevos activos.
* Editar información de activos existentes.
* Eliminar activos.
* Registrar nuevos clientes.
* Consultar información de clientes.
* Editar clientes.
* Eliminar clientes.
* Permitir el registro de usuarios.
* Permitir iniciar y cerrar sesión.
* Permitir modificar los datos personales del usuario.
* Centralizar la información de inversiones en una única plataforma.

---

# 💰 Gestión de inversiones

La sección **Mercado** permite administrar los diferentes activos disponibles dentro de la plataforma.

Cada activo contiene información relevante para su identificación y clasificación.

### Información de los activos

Entre los datos almacenados se encuentran:

* Nombre del activo.
* Ticker.
* Código CNV.
* Código ISIN.
* Tipo de activo.
* Mercado al que pertenece.
* Fecha de alta.
* Código interno único.

---

## 📈 Tipos de activos

Actualmente la aplicación permite trabajar con diferentes tipos de instrumentos:

* **Título Público**
* **Obligación Negociable**
* **Fondo Común de Inversión**
* **Plazo Fijo**

Esto permite organizar los activos según el tipo de inversión al que pertenecen.

---

# 🔎 Consulta y búsqueda de activos

La plataforma cuenta con un listado general de activos donde el usuario puede consultar la información disponible.

Además, permite realizar búsquedas para encontrar rápidamente un activo.

El sistema puede utilizar diferentes datos para localizar instrumentos, como:

* Nombre.
* Ticker.

Esto resulta especialmente útil cuando existe una gran cantidad de activos registrados.

---

# ➕ Alta de activos

Desde la sección de Mercado es posible agregar nuevos activos.

El formulario permite ingresar información como:

* Nombre.
* Ticker.
* Código CNV.
* ISIN.
* Tipo de mercado.

La fecha de alta y el código interno son generados automáticamente por el sistema.

---

# ✏️ Edición de activos

Los activos existentes pueden ser modificados desde la plataforma.

Esta funcionalidad permite mantener actualizada la información almacenada cuando alguno de los datos del instrumento cambia.

---

# 🗑️ Eliminación de activos

La aplicación también permite eliminar activos.

Antes de realizar la eliminación se presenta una pantalla de confirmación para evitar borrar información accidentalmente.

El usuario puede:

* Confirmar la eliminación.
* Cancelar la operación.

---

# 👥 Gestión de clientes

La sección **Clientes** permite administrar la información de las personas o empresas que utilizan los servicios de inversión.

Cada cliente puede contar con información como:

* Nombre.
* Apellido.
* DNI.
* CUIT.
* Teléfono.
* Código interno.

---

## ➕ Alta de clientes

El sistema permite registrar nuevos clientes mediante un formulario.

Una vez creado el cliente, la aplicación muestra su información detallada y permite acceder a las diferentes acciones disponibles.

---

## 🔍 Consulta de clientes

Los clientes registrados pueden visualizarse mediante un listado general.

También es posible buscar clientes por nombre para facilitar la localización de un registro específico.

---

## ✏️ Edición de clientes

La información de los clientes puede ser modificada posteriormente.

Esto permite mantener actualizados datos como:

* Nombre.
* Apellido.
* DNI.
* CUIT.
* Teléfono.

---

## 🗑️ Eliminación de clientes

Los clientes también pueden ser eliminados del sistema.

La eliminación se realiza mediante una vista de confirmación antes de ejecutar la operación.

---

# 🔐 Sistema de usuarios

La aplicación cuenta con un sistema de autenticación desarrollado utilizando las funcionalidades de autenticación incluidas en Django.

Los usuarios pueden:

* Registrarse.
* Iniciar sesión.
* Cerrar sesión.
* Consultar su perfil.
* Editar sus datos personales.

---

## 📝 Registro

Los nuevos usuarios pueden crear una cuenta desde la sección de registro.

El sistema utiliza el sistema de usuarios de Django para almacenar y gestionar las credenciales de forma segura.

---

## 🔑 Inicio de sesión

Los usuarios registrados pueden iniciar sesión utilizando su:

* Usuario.
* Contraseña.

Una vez autenticado, el sistema identifica al usuario y permite acceder a las funcionalidades correspondientes.

---

## 👤 Perfil

Cada usuario dispone de un perfil donde puede consultar sus datos personales.

Entre ellos:

* Nombre de usuario.
* Email.
* Nombre.
* Apellido.

También puede modificar estos datos desde la sección de edición de perfil.

---

## 🚪 Cierre de sesión

El usuario puede cerrar su sesión desde el menú principal de la aplicación.

El sistema utiliza el mecanismo de sesiones de Django para administrar el estado de autenticación.

---

# 🧭 Navegación

La aplicación cuenta con un menú de navegación principal que permite acceder rápidamente a las diferentes secciones.

Entre las secciones previstas se encuentran:

* 🏠 Inicio
* 📊 Mercado
* 👥 Clientes

- 👤 Perfil
- 🔐 Login / Registro

La navegación está centralizada mediante un template base reutilizable.

---

# 🎨 Diseño

La interfaz utiliza un diseño basado en **Bootstrap 5**, combinado con estilos personalizados.

### Características visuales

* Fondo oscuro.
* Tonos grises.
* Color naranja como color principal.
* Cards para mostrar información.
* Tablas para listados.
* Botones diferenciados según la acción.
* Navbar horizontal.
* Diseño responsive.

El objetivo es ofrecer una interfaz similar a una plataforma moderna de información y gestión financiera.

---

# 🛠️ Tecnologías utilizadas

## Backend

* **Python**
* **Django**
* Django ORM
* Django Authentication System
* Class Based Views (CBV)

## Frontend

* HTML5
* CSS3
* Bootstrap 5
* Django Templates

## Base de datos

* SQLite

## Herramientas

* Visual Studio Code
* Git
* GitHub
* Entorno virtual `.venv`

---

# 📁 Estructura del proyecto

Una estructura aproximada del proyecto es:

```text
Proyecto_final/
│
├── Mercado/
│   ├── migrations/
│   ├── templates/
│   │   └── Mercado/
│   │       ├── base.html
│   │       ├── index.html
│   │       ├── list_mercado.html
│   │       ├── ver_activo.html
│   │       ├── crear_activo.html
│   │       ├── editar_activo.html
│   │       └── consulta_eliminar_activo.html
│   │
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── forms.py
│
├── clientes/
│   ├── migrations/
│   ├── templates/
│   │   └── clientes/
│   │       ├── list_clientes.html
│   │       ├── crear_cliente.html
│   │       ├── detalle_cliente.html
│   │       ├── clientes_form.html
│   │       └── cliente_consultar_eliminar.html
│   │
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── usuarios/
│   ├── migrations/
│   ├── templates/
│   │   └── usuarios/
│   │       ├── registro.html
│   │       ├── login.html
│   │       ├── perfil.html
│   │       └── editar_perfil.html
│   │
│   ├── views.py
│   └── urls.py
│
├── inversiones/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── manage.py
├── db.sqlite3
└── README.md
```

---

# ⚙️ Instalación

Para ejecutar el proyecto localmente es necesario tener instalado Python.

### 1. Clonar el repositorio

```bash
git clone URL_DEL_REPOSITORIO
```

Ingresar a la carpeta:

```bash
cd Proyecto_final
```

---

### 2. Crear el entorno virtual

```bash
python -m venv .venv
```

---

### 3. Activar el entorno virtual

En Windows:

```powershell
.venv\Scripts\activate
```

---

### 4. Instalar Django

```bash
pip install django
```

---

### 5. Aplicar las migraciones

```bash
python manage.py migrate
```

---

### 6. Crear un usuario administrador

Opcionalmente se puede crear un superusuario:

```bash
python manage.py createsuperuser
```

---

### 7. Ejecutar el servidor

```bash
python manage.py runserver
```

La aplicación estará disponible normalmente en:

```text
http://127.0.0.1:8000/
```

---

# 🔑 Administración

Django proporciona también un panel administrativo que permite gestionar la información directamente desde:

```text
http://127.0.0.1:8000/admin/
```

Para acceder es necesario utilizar un usuario creado mediante:

```bash
python manage.py createsuperuser
```

---

# 🔄 Flujo general de la aplicación

El funcionamiento general puede resumirse de la siguiente manera:

```text
                    ┌─────────────────┐
                    │     INICIO      │
                    └────────┬────────┘
                             │
              ┌──────────────┼──────────────┐
              │              │              │
              ▼              ▼              ▼
          MERCADO         CLIENTES       USUARIOS
              │              │              │
              ▼              ▼              ▼
          Activos         Clientes       Registro
              │              │              │
        ┌─────┼─────┐    ┌───┼───┐        Login
        │     │     │    │   │   │          │
        ▼     ▼     ▼    ▼   ▼   ▼          ▼
       Ver   Editar  Eliminar   Editar   Perfil
        │
        ▼
      Crear
```

---

# 🔮 Próximas funcionalidades

La plataforma puede continuar creciendo incorporando nuevas funcionalidades.

Algunas posibles mejoras son:

### 📊 Dashboard de inversiones

Crear un panel donde el usuario pueda visualizar:

* Valor total de su cartera.
* Distribución por tipo de activo.
* Cantidad de activos.
* Rendimiento.
* Evolución de la cartera.

### 📈 Simulador de inversiones

Permitir ingresar:

* Capital inicial.
* Tipo de inversión.
* Plazo.
* Tasa de rendimiento.

Y calcular una estimación del capital final.

### 💼 Cartera de inversión

Crear una relación entre:

```text
Usuario → Cartera → Activos
```

para que cada usuario pueda visualizar específicamente los activos que posee.

### 📜 Historial de operaciones

Registrar:

* Compra.
* Venta.
* Fecha.
* Cantidad.
* Precio.
* Comisión.
* Resultado.

### 📊 Gráficos

Agregar gráficos para mostrar:

* Distribución de cartera.
* Evolución del patrimonio.
* Rendimiento.
* Distribución por tipo de activo.

### 🔔 Alertas

Permitir configurar alertas para determinados activos o condiciones de mercado.

---

# 📌 Estado actual

Actualmente la aplicación cuenta con:

* [x] Gestión de activos.
* [x] Alta de activos.
* [x] Consulta de activos.
* [x] Edición de activos.
* [x] Eliminación de activos.
* [x] Búsqueda de activos.
* [x] Gestión de clientes.
* [x] Alta de clientes.
* [x] Consulta de clientes.
* [x] Edición de clientes.
* [x] Eliminación de clientes.
* [x] Registro de usuarios.
* [x] Login.
* [x] Logout.
* [x] Perfil de usuario.
* [x] Edición de datos personales.
* [x] Panel de administración de Django.
* [x] Diseño basado en Bootstrap 5.
* [x] Navbar reutilizable mediante `base.html`.

---

# 👨‍💻 Autor

Proyecto desarrollado como trabajo final del curso de **Python/Django**.

Tecnologías principales:

**Python + Django + Bootstrap 5 + SQLite**
