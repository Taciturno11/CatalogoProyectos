from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    proyectos = [
        {
            'nombre': 'Quick Access',
            'url': 'http://10.182.18.70:5173/',
            'descripcion': 'Pagina Operativa, ventas, inventario, etc.',
            # DATOS AÑADIDOS
            'tecnologias': ['React', 'Node.js', 'Tailwind CSS', 'Sqlserver'],
            'preview_video': 'quickAcess.mp4'  # <-- ¡Coloca tu archivo en la carpeta 'static'!
        },
        {
            'nombre': 'Gestión de Empleados',
            'url': 'http://10.182.18.70:5174/login',
            'descripcion': 'Panel de control administratito',
            # DATOS AÑADIDOS
            'tecnologias': ['Node.js', 'JavaScript', 'Bootstrap','Sqlserver'],
            'preview_video': 'gestionEmpleados.mp4'
        },
        {
            'nombre': 'Formación de Empleados/Capacitacion',
            'url': 'http://10.182.18.70:5175/',
            'descripcion': 'Control de las asistencias y evaluaciones de los empleados',
            # DATOS AÑADIDOS
            'tecnologias': ['Node.js', 'JavaScript', 'Bootstrap','SQLserver'],
            'preview_video': 'formacion.mp4'
        },
        {
            'nombre': 'Claro Whatsapp',
            'url': 'http://10.182.18.70:5176/',
            'descripcion': 'Seguimiento de ventas y stock de inventario en whatsapp',
            # DATOS AÑADIDOS
            'tecnologias': ['Node.js', 'JavaScript', 'Tailwind CSS','SQLserver'],
            'preview_video': 'ClaroWasap.mp4'
        },
        {
            'nombre': 'Seguimiento de Tareas',
            'url': 'http://10.182.18.70:5178/',
            'descripcion': 'Seguimiento de tareas y proyectos',
            # DATOS AÑADIDOS
            'tecnologias': ['Node.js', 'JavaScript', 'Bootstrap','SQLserver'],
            'preview_video': 'Tareas.mp4'
        },
        {
            'nombre': 'Asistencias',
            'url': 'https://app.powerbi.com/view?r=eyJrIjoiNDQ3Mzk4YmQtNjJhZS00OTAxLTgxYjQtMDMxNDQxMzA1NGMwIiwidCI6IjdlYWIxY2VkLWNkZTUtNDZjYS04NDQwLWRkM2M1ZTU3ZjdhZiIsImMiOjR9',
            'descripcion': 'control de asistencias de los empleados',
            # DATOS AÑADIDOS
            'tecnologias': ['SQLserver','Power BI','python'],
            'preview_video': 'asistencias.mp4'
        }

    ]
    return render_template('index.html', proyectos=proyectos)


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5180)