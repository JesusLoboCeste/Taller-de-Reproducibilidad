# Guía del Estudiante: Actividad Práctica 2 - Taller de Reproducibilidad

**Duración estimada:** 45-60 minutos

## Objetivo
Transformar un proyecto de "código espagueti" no reproducible en un proyecto de ingeniería de software profesional listo para investigación.

## Escenario
Acabas de recibir el código de un paper prometedor (`bad_project`). Tu jefe te pide que reproduzcas los resultados para validarlos. Sin embargo, al abrir el código, te encuentras con un desastre.

El proyecto está en la carpeta `bad_project`.

## Pasos

### 1. Diagnóstico (5 min)
Abre `bad_project/training_script_final_v2.py` e identifica al menos 3 problemas graves que impiden que este código se ejecute en tu máquina hoy (o en la de tu compañero mañana).

### 2. Estructura de Directorios (10 min)
Crea una nueva carpeta llamada `mi_proyecto_reproducible`.
Organiza tu proyecto siguiendo una estructura estándar (puedes inspirarte en el standar [Cookiecutter Data Science](https://cookiecutter-data-science.drivendata.org/#example))

### 3. Gestión de Dependencias (10 min)
Crea un archivo `requirements.txt` con las versiones exactas de las librerías que necesitas.

### 4. Refactorización del Código (20 min)
Crea un nuevo archivo `src/train.py` para corregir los errores del código original.

### 5. Control de Versiones (5 min)
Inicia un repositorio git en tu carpeta.
```bash
git init
```
Crea un `.gitignore` para no subir archivos basura (`__pycache__`, modelos pesados, datasets grandes si fuera el caso).

### 6. Verificación (Final)
Ejecuta tu script nuevo.
¿Se ejecuta sin errores?
¿Si lo ejecutas 3 veces, da exactamente el mismo accuracy las 3 veces?
