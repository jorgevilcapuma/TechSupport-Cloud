from flask import Flask, render_template, request, redirect, url_for, flash
from database import conectar
from flask_mail import Mail, Message
import datetime

app = Flask(__name__)
app.secret_key = 'supersecretkey' # Necesario para flash messages

# =========================
#  CONFIG CORREO
# =========================
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USE_SSL'] = False
app.config['MAIL_USERNAME'] = 'jorge.vilcapuma.t@vallegrande.edu.pe'
app.config['MAIL_PASSWORD'] = 'pykm mdgf xyqt lnfu'  # APP PASSWORD
app.config['MAIL_DEFAULT_SENDER'] = app.config['MAIL_USERNAME']

mail = Mail(app)

@app.route('/')
def inicio():
    return render_template('index.html')

@app.route('/nosotros')
def nosotros():
    return render_template('nosotros.html')

@app.route('/servicios')
def servicios():
    return render_template('servicios.html')

@app.route('/contacto', methods=['GET'])
def contacto():
    return render_template('contacto.html')

@app.route('/enviar_contacto', methods=['POST'])
def enviar_contacto():
    if request.method == 'POST':
        nombre = request.form.get("nombre")
        correo = request.form.get("correo")
        telefono = request.form.get("telefono")
        servicio = request.form.get("servicio")
        mensaje = request.form.get("mensaje")

        # VALIDACIÓN
        if not nombre or not correo or not servicio or not mensaje:
            flash("Por favor, completa todos los campos requeridos.", 'danger')
            return redirect(url_for('contacto'))

        # 1. Guardar en la Base de Datos
        try:
            db = conectar()
            cursor = db.cursor()
            sql = "INSERT INTO clientes (nombre, correo, telefono, servicio, mensaje) VALUES (%s, %s, %s, %s, %s)"
            val = (nombre, correo, telefono, servicio, mensaje)
            cursor.execute(sql, val)
            db.commit()
            flash('¡Gracias por contactarnos! Tu solicitud ha sido registrada.', 'success')
        except Exception as e:
            flash(f'Hubo un error al registrar tu solicitud en la base de datos: {e}', 'danger')
            return redirect(url_for('contacto'))
        finally:
            if 'db' in locals() and db.is_connected():
                cursor.close()
                db.close()

        # 2. Enviar Correo
        try:
            msg = Message(
                subject=f"Nueva solicitud de servicio: {servicio}",
                recipients=["jorge.vilcapuma.t@vallegrande.edu.pe"] # Correo de destino
            )
            # Asignamos el cuerpo en texto plano y el cuerpo en HTML
            msg.body = f"Nueva solicitud de servicio de: {nombre} <{correo}>. Servicio: {servicio}. Mensaje: {mensaje}"
            msg.html = f"""
<div style="font-family: Arial, sans-serif; background-color: #f8fafc; padding: 30px;">
  <div style="max-width: 650px; margin: auto; background: white; border-radius: 20px; overflow: hidden; box-shadow: 0 10px 30px rgba(0,0,0,0.08); border: 1px solid #e2e8f0;">

    <!-- HEADER -->
    <div style="background-color: #0c53d6; color: white; padding: 35px; text-align: center;">
      <h1 style="margin: 0; font-size: 32px; font-weight: bold;">
        TechSupport Cloud
      </h1>
      <p style="margin-top: 10px; opacity: 0.9; font-size: 15px;">
        Nueva solicitud recibida desde el formulario de contacto
      </p>
    </div>

    <!-- BODY -->
    <div style="padding: 35px;">

      <h2 style="color: #1e293b; margin-bottom: 25px; font-size: 22px; font-weight: bold;">
        📋 Información de la Solicitud
      </h2>

      <table style="width: 100%; border-collapse: collapse;">
        <tr style="border-bottom: 1px solid #e2e8f0;">
          <td style="padding: 14px; background-color: #f8fafc; font-weight: bold; width: 180px; font-size: 13px; color: #475569;">
            👤 Nombre Cliente
          </td>
          <td style="padding: 14px; font-size: 14px; color: #334155;">
            {nombre}
          </td>
        </tr>
        <tr style="border-bottom: 1px solid #e2e8f0;">
          <td style="padding: 14px; background-color: #f8fafc; font-weight: bold; font-size: 13px; color: #475569;">
            📧 Correo
          </td>
          <td style="padding: 14px; font-size: 14px; color: #334155;">
            {correo}
          </td>
        </tr>
        <tr style="border-bottom: 1px solid #e2e8f0;">
          <td style="padding: 14px; background-color: #f8fafc; font-weight: bold; font-size: 13px; color: #475569;">
            📞 Teléfono
          </td>
          <td style="padding: 14px; font-size: 14px; color: #334155;">
            {telefono or 'No proporcionado'}
          </td>
        </tr>
        <tr style="border-bottom: 1px solid #e2e8f0;">
          <td style="padding: 14px; background-color: #f8fafc; font-weight: bold; font-size: 13px; color: #475569;">
            🛠️ Servicio Requerido
          </td>
          <td style="padding: 14px; font-size: 14px; color: #334155;">
            {servicio}
          </td>
        </tr>
      </table>

      <!-- MENSAJE -->
      <div style="margin-top: 35px;">
        <h3 style="color: #1e293b; margin-bottom: 15px; font-weight: bold;">
          💬 Mensaje del Cliente
        </h3>
        <div style="background-color: #f1f5f9; padding: 25px; border-radius: 14px; line-height: 1.7; color: #475569; border: 1px solid #e2e8f0; font-size: 14px;">
          {mensaje}
        </div>
      </div>

      <!-- BOTÓN DE ACCIÓN -->
      <div style="text-align: center; margin-top: 35px;">
        <a href="mailto:{correo}"
           style="display: inline-block; background-color: #0c53d6; color: white; text-decoration: none; padding: 14px 28px; border-radius: 12px; font-weight: bold; font-size: 15px; transition: background-color 0.3s;"
           onmouseover="this.style.backgroundColor='#0a43b0'" onmouseout="this.style.backgroundColor='#0c53d6'">
           ✉️ Responder al Cliente
        </a>
      </div>

    </div>

    <!-- FOOTER -->
    <div style="background-color: #f8fafc; padding: 20px; text-align: center; font-size: 12px; color: #64748b; border-top: 1px solid #e2e8f0;">
      © {datetime.date.today().year} TechSupport Cloud - Sistema de Notificaciones
    </div>

  </div>
</div>
"""
            mail.send(msg)
            flash('Tu correo ha sido enviado al equipo de soporte.', 'success')
        except Exception as e:
            flash(f'Hubo un error al enviar el correo de notificación: {e}', 'danger')

        return redirect(url_for('contacto'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)