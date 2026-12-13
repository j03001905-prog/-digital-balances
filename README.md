# El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas

## Proyecto: DigitalBalance

**Integrantes:** [completar: nombre(s)]

**Fecha:** [completar: fecha de entrega]

## Objetivo del sistema

Desarrollar un sistema funcional en Python que registre las horas de las actividades diarias del usuario, calcule el porcentaje de uso tecnológico y entregue un diagnóstico con recomendaciones, para reflexionar sobre el impacto de las nuevas tecnologías en la vida diaria y promover un uso equilibrado.

## Descripción de funcionalidades

1. **Registrar actividades diarias:** el usuario ingresa las horas de sus actividades con tecnología (redes sociales, estudio o trabajo con tecnología y entretenimiento digital) y sin tecnología (horas sin pantallas y sueño). El programa valida que cada dato sea un número entre 0 y 24; si no es válido, lo vuelve a pedir.
2. **Calcular porcentaje de uso tecnológico:** el programa suma el total de horas registradas y calcula qué porcentaje corresponde a actividades con tecnología.
3. **Consultar diagnóstico:** según el porcentaje, el nivel de uso se clasifica como Equilibrado (hasta el 40 %), Moderado (del 41 % al 60 %) o Excesivo (más del 60 %).
4. **Recibir recomendaciones:** de acuerdo con el nivel, el programa muestra una recomendación para mejorar el equilibrio digital.
5. **Realizar un nuevo registro:** al terminar, el programa pregunta si se desea hacer otro registro; si la respuesta es sí, el proceso se repite, y si es no, muestra el mensaje de despedida.

## Contenidos aplicados

- **Estructuras repetitivas:** el registro se repite con un bucle `while` hasta que el usuario decide no hacer otro, y la validación de datos también usa `while`.
- **Estructuras condicionales:** la validación de los datos y el nivel de uso (Equilibrado, Moderado o Excesivo) se deciden con `if`, `elif` y `else`.
- **Organización del código:** una función para pedir y validar las horas, variables claras y comentarios en cada parte.
- **Control de versiones:** repositorio en GitHub con el código, los diagramas y este README.

## Diagramas

En la carpeta `diagramas`:

- `diagrama-casos-de-uso.png` — casos de uso del usuario en el sistema DigitalBalance.
- `diagrama-flujo.png` — flujo del programa: bienvenida, registro, validación, cálculo, diagnóstico y nuevo registro.
- `diagrama-arquitectura.png` — arquitectura del sistema: interfaz, entrada de datos, procesamiento, evaluación y salida.

## Cómo ejecutar

1. Tener Python 3 instalado.
2. En la carpeta del proyecto, ejecutar:

```bash
python main.py
```

3. Ingresar las horas de cada actividad y seguir las instrucciones en pantalla.
