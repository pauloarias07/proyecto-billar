# Juego de Billar

Videojuego de billar desarrollado en Python utilizando la biblioteca Pygame. Permite jugar partidas entre dos personas, enfrentarse a una computadora con diferentes niveles de dificultad o practicar individualmente.

El proyecto incorpora un sistema de registro e inicio de sesión de usuarios, una interfaz gráfica interactiva y una simulación del movimiento y las colisiones de las bolas.

## 1. Descripción del proyecto

El objetivo de este proyecto es desarrollar un videojuego de billar que permita al usuario interactuar con una mesa de juego, controlar los lanzamientos mediante el mouse y disfrutar de diferentes modalidades de partida.

El programa aplica conceptos de programación como funciones, listas, matrices, estructuras de control, validación de datos, almacenamiento de información y operaciones matemáticas.

## 2. Modalidades de juego

### 2.1. Jugador contra jugador

Permite que dos personas jueguen en el mismo computador, alternando sus turnos para realizar lanzamientos y acumular puntos.

### 2.2. Jugador contra computadora

Permite enfrentarse a un oponente controlado por el programa. La computadora analiza las posiciones de las bolas y las troneras para calcular sus lanzamientos.

Esta modalidad cuenta con tres niveles de dificultad:

- **Fácil:** la computadora realiza lanzamientos con mayor variación en su dirección y fuerza.
- **Medio:** utiliza lanzamientos con menor variación y mayor precisión.
- **Difícil:** realiza lanzamientos con una variación mínima en su dirección.

### 2.3. Modo práctica

Permite jugar individualmente sin competir contra otro jugador. La partida puede finalizar al alcanzar 100 puntos, introducir la bola negra o quedarse sin bolas disponibles en la mesa.

## 3. Características principales

- Registro de usuarios mediante nombre de usuario, correo electrónico y contraseña.
- Inicio de sesión con un máximo de tres intentos.
- Validación de los datos ingresados.
- Almacenamiento de usuarios en un archivo de texto.
- Protección de contraseñas mediante funciones hash SHA-256 y una sal individual.
- Interfaz gráfica con menús, botones y pantallas de resultados.
- Sistema de puntuación.
- Simulación del movimiento de las bolas.
- Detección de colisiones entre bolas.
- Rebotes contra los bordes de la mesa.
- Detección de bolas introducidas en las troneras.
- Distribución aleatoria de las bolas al iniciar una partida.
- Control de dirección y fuerza de los lanzamientos mediante el mouse.

## 4. Controles

| Acción | Control |
|---|---|
| Seleccionar opciones | Clic izquierdo del mouse |
| Seleccionar la bola blanca | Clic izquierdo sobre la bola |
| Preparar un lanzamiento | Arrastrar el mouse hacia atrás |
| Ejecutar el lanzamiento | Soltar el botón izquierdo |
| Volver al menú durante una partida | Tecla ESC |
| Confirmar datos | Tecla ENTER |
| Borrar caracteres | Tecla BACKSPACE |
| Cancelar una entrada | Tecla ESC |

## 5. Tecnologías utilizadas

- **Python:** lenguaje de programación utilizado para desarrollar la lógica del videojuego.
- **Pygame:** biblioteca utilizada para crear la interfaz gráfica, gestionar eventos y controlar la ejecución del juego.
- **Math:** utilizada para realizar cálculos de distancias, ángulos y movimiento.
- **Random:** utilizada para generar distribuciones aleatorias y variaciones en los lanzamientos de la computadora.
- **Hashlib:** utilizada para calcular los hashes de las contraseñas.
- **Re:** utilizada para validar los formatos de los datos ingresados.
- **OS:** utilizada para comprobar la existencia del archivo de usuarios.

## 6. Requisitos

Para ejecutar el proyecto se necesita:

- Python 3 instalado.
- Biblioteca Pygame.
- Un computador con capacidad para ejecutar aplicaciones gráficas.

## 7. Instalación y ejecución

### 7.1. Descargar el proyecto

Clona el repositorio desde una terminal:

git clone https://github.com/pauloarias07/proyecto-billar.git

También puedes descargar el proyecto desde GitHub mediante la opción **Code > Download ZIP**.

### 7.2. Ingresar a la carpeta

cd proyecto-billar

### 7.3. Instalar Pygame

pip install pygame

### 7.4. Ejecutar el videojuego

python arias-paulo-proyecto-final-billar.py

Al iniciar el programa aparecerá la pantalla de registro e inicio de sesión. Después de acceder a una cuenta, podrás seleccionar la modalidad de juego y comenzar una partida.

## 8. Autor

**Paulo José Arias Castro**

Proyecto académico desarrollado individualmente como ejercicio de aplicación de los fundamentos de programación y desarrollo de software.

## 9. Licencia

Proyecto desarrollado con fines académicos y educativos.
