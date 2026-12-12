# ADIVINA EL NÚMERO

### Proyecto integrador de Lógica de Programación I

**Universidad:** Universidad Internacional del Ecuador (UIDE)  
**Carrera:** Ingeniería en Inteligencia Artificial  
**Asignatura:** Lógica de Programación I  
**Estudiante:** Edwin León Buenaño Cobos  
**Docente:** Mónica Patricia Salazar Tapia  
**Nombre del proyecto:** Adivina el número  
**Lenguaje de programación:** Python  
**Interfaz gráfica:** Tkinter  
**Versión del proyecto:** 100 % — Programa terminado  
**Fecha:** Diciembre de 2026

## 2. Introducción

El presente proyecto, denominado «Adivina el número», fue desarrollado como parte de la asignatura Lógica de Programación I de la carrera de Ingeniería en Inteligencia Artificial, con el propósito de aplicar los conocimientos adquiridos durante el desarrollo de las cuatro unidades de estudio.

El proyecto consiste en un juego interactivo en el que el usuario piensa un número entero entre 1 y 100, mientras que el programa intenta adivinarlo mediante el algoritmo de búsqueda binaria. Para lograrlo, el sistema realiza diferentes propuestas y utiliza las respuestas del jugador para reducir progresivamente el intervalo de búsqueda hasta encontrar el número.

Durante su desarrollo se utilizaron herramientas como Python, Visual Studio Code y la biblioteca Tkinter para crear una interfaz gráfica que permita la interacción entre el usuario y el programa.

El proyecto se desarrolló progresivamente, comenzando con la planificación y elaboración de los diagramas, continuando con la programación de las funcionalidades principales y finalizando con la implementación y comprobación del sistema completo.

Este trabajo me permitió relacionar los conocimientos teóricos de la asignatura con su aplicación práctica, comprender mejor el funcionamiento de las estructuras de programación y reconocer la importancia de la lógica para desarrollar soluciones informáticas.

## 3. Descripción del problema

Durante el aprendizaje de la programación, uno de los principales desafíos es comprender cómo aplicar las estructuras lógicas y los algoritmos para resolver problemas de manera ordenada y eficiente.

Un ejemplo es la búsqueda de un número dentro de un intervalo determinado. Si realizamos esta búsqueda de manera secuencial, comprobando los números uno por uno, podríamos necesitar hasta 100 intentos para encontrar un número entre 1 y 100.

Ante esta situación, surgió la idea de desarrollar un juego que permitiera aplicar el algoritmo de búsqueda binaria, aprovechando el orden de los números para reducir progresivamente las posibilidades y encontrar el resultado en una menor cantidad de intentos.

Otro aspecto importante fue lograr que el programa pudiera interactuar con el usuario mediante una interfaz gráfica sencilla, interpretar sus respuestas y verificar que fueran coherentes con las propuestas anteriores.

De esta manera, el proyecto busca demostrar cómo la aplicación de la lógica de programación y la selección de un algoritmo adecuado permiten resolver un problema de forma más eficiente, relacionando los conocimientos adquiridos en clase con el desarrollo de una aplicación funcional.

## 4. Objetivos del proyecto

### 4.1. Objetivo general

Desarrollar un juego interactivo denominado «Adivina el número», utilizando Python y el algoritmo de búsqueda binaria, mediante la aplicación de los conocimientos adquiridos en la asignatura Lógica de Programación I, para demostrar cómo las estructuras de programación permiten resolver problemas de manera lógica, ordenada y eficiente.

### 4.2. Objetivos específicos

1. Analizar y comparar los algoritmos de búsqueda secuencial y binaria para seleccionar el método más eficiente en la resolución del problema planteado.
2. Diseñar la estructura y el funcionamiento del programa mediante diagramas de casos de uso, arquitectura y flujo, que permitan representar las principales funcionalidades del sistema.
3. Implementar el juego utilizando Python y la biblioteca Tkinter, aplicando variables, operadores, estructuras condicionales, funciones y estructuras repetitivas.
4. Incorporar mecanismos de validación que permitan identificar respuestas contradictorias del usuario y mantener el funcionamiento correcto del programa.
5. Comprobar el funcionamiento del juego mediante pruebas que permitan verificar la búsqueda del número, el control de intentos, el reinicio y la finalización de la aplicación.
6. Documentar el desarrollo del proyecto mediante GitHub, integrando los archivos del programa, los diagramas, el cronograma de actividades y la explicación de sus funcionalidades.

## 5. Descripción y funcionamiento del sistema

«Adivina el número» cuenta con una interfaz gráfica desarrollada mediante la biblioteca Tkinter, que permite al usuario interactuar de manera sencilla con el programa.

Al iniciar el juego, el sistema presenta una propuesta numérica y espera la respuesta del jugador. Dependiendo de la opción seleccionada, actualiza el intervalo de búsqueda y genera una nueva propuesta hasta encontrar el número.

La aplicación dispone de cinco botones principales:

1. **Mayor:** indica que el número pensado es mayor que la propuesta presentada.
2. **Menor:** indica que el número pensado es menor que la propuesta.
3. **Correcto:** confirma que el programa ha encontrado el número.
4. **Jugar de nuevo:** permite iniciar una nueva partida, restableciendo el intervalo y el contador de intentos.
5. **Salir del juego:** permite cerrar la aplicación.

Durante la partida, la interfaz muestra el número propuesto, la cantidad de intentos realizados y el intervalo de números que todavía pueden ser considerados.

El programa también incorpora un mecanismo de validación de respuestas. Cuando el usuario proporciona una respuesta contradictoria que deja el intervalo sin números posibles, aparece un mensaje de advertencia. En este caso, se conservan los límites anteriores y el contador de intentos, permitiendo que el jugador continúe o reinicie la partida.

Cuando el usuario confirma que el número propuesto es correcto, el sistema muestra un mensaje de felicitación, informa el número de intentos utilizados y desactiva los botones Mayor, Menor y Correcto. El jugador puede comenzar una nueva partida o salir del programa.

De esta manera, la aplicación permite al usuario comprobar el funcionamiento del juego mediante una interacción sencilla, organizada y comprensible.

## 6. Algoritmo de búsqueda binaria y estructura lógica del programa

El funcionamiento lógico del programa se basa en el algoritmo de búsqueda binaria, que permite reducir progresivamente el intervalo de búsqueda mediante el cálculo de su punto medio.

Para implementar este procedimiento se utilizan cuatro variables principales:

- **low:** representa el límite inferior del intervalo.
- **high:** representa el límite superior del intervalo.
- **guess:** almacena el número propuesto por el programa.
- **tries:** registra la cantidad de intentos realizados.

El cálculo de cada propuesta se realiza mediante la siguiente expresión:

```python
guess = (low + high) // 2
```

El operador `//` permite obtener el resultado de una división entera, evitando valores decimales.

Cuando el usuario selecciona **Mayor**, el límite inferior se actualiza mediante `low = guess + 1`. Si selecciona **Menor**, se modifica el límite superior mediante `high = guess - 1`.

Después de cada actualización, el programa calcula una nueva propuesta utilizando los límites establecidos.

Las estructuras condicionales permiten interpretar las respuestas del usuario y verificar que los límites sean coherentes. Si una respuesta genera un intervalo inválido, el sistema muestra una advertencia sin modificar los valores anteriores.

El programa también utiliza funciones para organizar sus operaciones, controlar las respuestas del usuario, restablecer los valores al iniciar una nueva partida y finalizar la aplicación.

Esta estructura permite aplicar los conocimientos de variables, operadores, condicionales y funciones adquiridos durante la asignatura.

## 7. Aplicación de los conocimientos de las cuatro unidades

El desarrollo del proyecto «Adivina el número» permitió integrar los conocimientos adquiridos durante las cuatro unidades de Lógica de Programación I, relacionando los conceptos estudiados con su aplicación práctica en Python.

### 7.1. Fundamentos de lógica y diseño de algoritmos

Un algoritmo es una secuencia ordenada de instrucciones que permite resolver un problema.

En esta etapa se aplicaron los principios de planificación y representación de procesos mediante los diagramas de casos de uso, arquitectura y flujo, que sirvieron como guía para desarrollar el programa.

### 7.2. Variables, operadores y estructuras condicionales

Las variables permiten almacenar información que puede cambiar durante la ejecución del programa, mientras que los operadores realizan cálculos y comparaciones.

Las estructuras condicionales, como `if`, permiten ejecutar determinadas instrucciones cuando se cumple una condición.

Estos conocimientos se aplicaron para controlar las decisiones del programa, actualizar los valores necesarios y validar las respuestas del usuario.

### 7.3. Estructuras repetitivas

Las estructuras repetitivas permiten ejecutar instrucciones varias veces sin necesidad de escribirlas nuevamente.

Durante las clases se estudiaron los bucles `while` y `for`, utilizados para automatizar tareas y controlar repeticiones.

En el proyecto se implementó un bucle `for` que recorre los botones de respuesta para activarlos o desactivarlos según el estado de la partida.

La interacción principal del juego funciona mediante eventos de Tkinter, que ejecutan las acciones correspondientes cuando el usuario selecciona un botón.

### 7.4. Estructuras de datos y funciones

Las estructuras de datos permiten agrupar y organizar información. Durante esta unidad se estudiaron las listas, tuplas y diccionarios, así como sus principales características.

En el programa se utiliza una tupla para agrupar los tres botones de respuesta y recorrerlos mediante el bucle `for`.

También se implementaron funciones y métodos para distribuir las operaciones del juego, como calcular propuestas, validar respuestas, controlar el acierto y reiniciar una partida.

Esta organización facilita la comprensión del código y evita repetir instrucciones innecesariamente.

En conjunto, los conocimientos adquiridos durante la asignatura permitieron transformar el diseño inicial en una aplicación funcional, integrando la planificación, la lógica y la programación.

## 8. Diagramas del proyecto

Durante el desarrollo de «Adivina el número» se elaboraron tres diagramas que permitieron representar la estructura y el funcionamiento del sistema.

### 8.1. Diagrama de casos de uso

Representa las principales funciones del programa y la interacción del usuario con el sistema.

Este diagrama fue desarrollado durante el Aprendizaje Autónomo 1.

### 8.2. Diagrama de arquitectura

Permite visualizar la organización general del sistema y la relación entre sus componentes.

También fue elaborado durante el Aprendizaje Autónomo 1, como parte de la planificación inicial del proyecto.

### 8.3. Diagrama de flujo

Representa gráficamente la secuencia de operaciones, las decisiones y los procesos necesarios para ejecutar el juego.

Los tres diagramas forman parte de la documentación del proyecto y estarán disponibles en la carpeta `diagramas` del repositorio de GitHub. El diagrama de flujo de la versión final se conservará tanto en PDF como en formato editable, con el nombre **Diagrama de flujo 100%**.

## 9. Pruebas y resultados del programa

Durante el desarrollo de «Adivina el número» se realizaron pruebas para verificar las principales funcionalidades del sistema. Estas comenzaron en el Aprendizaje Autónomo 2 y se ampliaron con las características incorporadas en la versión final.

Las comprobaciones del programa contemplan las siguientes operaciones:

1. **Inicio del juego:** presentación de la primera propuesta numérica y del contador de intentos.
2. **Mayor y Menor:** actualización de los límites de búsqueda y generación de nuevas propuestas.
3. **Correcto:** confirmación del acierto, presentación del mensaje de felicitación y desactivación de los botones de respuesta.
4. **Validación de respuestas:** identificación de respuestas contradictorias mediante un mensaje de advertencia, sin modificar los valores anteriores.
5. **Jugar de nuevo:** restablecimiento de los valores iniciales, reinicio del contador y activación de los botones para comenzar una nueva partida.
6. **Salir del juego:** cierre de la aplicación.

La versión final integra estas funcionalidades y permite desarrollar nuevas partidas sin necesidad de cerrar y volver a ejecutar el programa.

El funcionamiento completo del sistema se presentará mediante un video demostrativo, conforme a las indicaciones de la docente.

## 10. Cronograma de desarrollo del proyecto

El proyecto «Adivina el número» se organizó en ocho semanas, considerando las etapas de planificación, diseño, programación, pruebas y documentación del sistema.

El siguiente cronograma presenta las principales actividades y los avances correspondientes al desarrollo del programa.

| Semana | Actividades realizadas o programadas | Avance del proyecto |
|---|---|---|
| **1** | Identificación del problema y selección del proyecto. | Definición de la propuesta inicial. |
| **2** | Investigación de diagramas y planificación del sistema. | Identificación de las funcionalidades principales. |
| **3** | Elaboración de los diagramas de casos de uso y arquitectura. | Diseño inicial del programa. |
| **4** | Análisis y comparación de los algoritmos de búsqueda secuencial y binaria. | Selección del algoritmo de búsqueda binaria. |
| **5** | Elaboración del diagrama de flujo e inicio de la programación en Python. | Desarrollo de la estructura inicial del juego. |
| **6** | Implementación de las funcionalidades principales, pruebas y configuración de GitHub. | Presentación del avance del 50 %. |
| **7** | Incorporación del reinicio, validaciones y actualización del diagrama de flujo. | Programa terminado al 100 %. |
| **8** | Organización del README, preparación del video demostrativo y publicación de los archivos finales. | Documentación y entrega final del proyecto. |

## 11. Impacto tecnológico y reflexión sobre el proyecto

El desarrollo de «Adivina el número» permite demostrar cómo la tecnología puede utilizarse como una herramienta de apoyo para el aprendizaje y la resolución de problemas mediante la programación.

Desde el ámbito educativo, el programa facilita la comprensión de conceptos como la lógica, los algoritmos y la toma de decisiones, permitiendo observar su aplicación mediante una interfaz interactiva.

En el aspecto visual, el diseño de la interfaz gráfica, la distribución de los botones, los colores y los mensajes permiten presentar la información de manera clara y organizada, facilitando la interacción del usuario con el programa.

Asimismo, demuestra que la utilización de un algoritmo adecuado puede contribuir a mejorar la eficiencia de un proceso, reduciendo la cantidad de operaciones necesarias para obtener un resultado.

A través de este proyecto comprendí la importancia de planificar, diseñar y comprobar una solución informática antes de considerarla terminada.

Esta experiencia también me permitió reconocer que el desarrollo tecnológico requiere combinar los conocimientos teóricos con su aplicación práctica, buscando soluciones funcionales, comprensibles y útiles para los usuarios.

## 12. Instrucciones de ejecución y documentación final

### 12.1. Requisitos para ejecutar el programa

Para utilizar «Adivina el número» se requiere:

- Tener instalado Python 3.
- Disponer de la biblioteca Tkinter.
- Contar con un computador compatible con la ejecución de aplicaciones gráficas de Python.

### 12.2. Ejecución del programa

Para iniciar el juego se deben seguir estos pasos:

1. Acceder al repositorio del proyecto en GitHub.
2. Descargar el archivo Python correspondiente al programa terminado, llamado `Adivina el numero 100 % .py`.
3. Abrir el archivo mediante Visual Studio Code o ejecutarlo desde una terminal con Python.
4. Ejecutar el programa para visualizar la interfaz gráfica y comenzar a jugar.

### 12.3. Organización del repositorio

El proyecto estará disponible en GitHub y contendrá los siguientes elementos:

- **Código Python:** archivo `Adivina el numero 100 % .py`, correspondiente al programa terminado.
- **Carpeta `diagramas`:** diagramas de casos de uso, arquitectura y flujo; este último en PDF y en formato editable.
- **README.md:** documentación del proyecto, incluyendo el cronograma de las ocho semanas.
- **Video demostrativo:** grabación del funcionamiento de la versión final del juego, que se incorporará después de su realización.

**Repositorio del proyecto:**

https://github.com/Galeodan60/Adivina_el_numero

### 12.4. Video demostrativo

El video permitirá observar el funcionamiento del programa terminado, incluyendo sus principales opciones, la validación de respuestas, el reinicio de una partida y la finalización del juego.

Su duración será aproximadamente de tres a cuatro minutos, conforme a las indicaciones de la docente.

Una vez grabado y publicado, se incorporará el enlace al video en este README.

### 12.5. Referencias bibliográficas

Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022). *Introduction to algorithms* (4th ed.). MIT Press.

Object Management Group. (2017). *OMG Unified Modeling Language (OMG UML), version 2.5.1*. https://www.omg.org/spec/UML/2.5.1

Python Software Foundation. (s. f.). *El tutorial de Python*. https://docs.python.org/es/3/tutorial/

Python Software Foundation. (s. f.). *tkinter — Interfaz de Python para Tcl/Tk*. https://docs.python.org/es/3/library/tkinter.html

