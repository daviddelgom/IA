import tkinter as tk
from tkinter import scrolledtext
import google.generativeai as genai
import os
from dotenv import load_dotenv

# --- 1. Cargar el contexto y la clave API ---

# Cargar las variables de entorno (la API Key) [cite: 65, 66]
load_dotenv()
API_KEY = os.getenv('API_KEY')  # [cite: 67]

# Verificar si la clave API se cargó correctamente
if not API_KEY:
    print("Error: No se encontró la API_KEY.")
    print("Asegúrate de crear un archivo .env con 'API_KEY=tu_clave_aqui'")
    exit()

# Configurar la API de Gemini [cite: 17]
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-2.5-flash')  # [cite: 18, 21]

# Cargar el contexto de la peluquería desde el archivo .txt
try:
    with open('servicios.txt', 'r', encoding='utf-8') as f:
        DATOS_PELUQUERIA = f.read()
except FileNotFoundError:
    print("Error: No se encontró el archivo 'servicios.txt'.")
    print("Asegúrate de que el archivo esté en la misma carpeta que el script.")
    exit()

# Prompt base para dar contexto al modelo [cite: 9, 39, 45]
PROMPT_BASE = f"""
Eres un asistente virtual para la panaderia "Colocate con pan". [cite: 11, 93]
Tu tarea es responder preguntas de los clientes.
Usa ÚNICAMENTE la siguiente información para generar tus respuestas. 
No inventes servicios, precios ni horarios.
Si te preguntan algo que no está en la información, responde amablemente que no tienes esa información.

--- INFORMACIÓN DE CONTEXTO ---
{DATOS_PELUQUERIA}
--- FIN DE LA INFORMACIÓN ---

Responde de forma breve y amigable.

Cliente: 
"""


# --- 2. Lógica para conectar con la API ---

def enviar_consulta():
    """
    Toma la pregunta del usuario, la envía a la API de Gemini
    y muestra la respuesta en la interfaz. [cite: 58]
    """
    pregunta_usuario = entrada_usuario.get()
    if not pregunta_usuario.strip():
        return

    # Mostrar la pregunta del usuario en el chat [cite: 82]
    texto_chat.config(state=tk.NORMAL)
    texto_chat.insert(tk.END, f"Tú: {pregunta_usuario}\n\n")
    texto_chat.config(state=tk.DISABLED)

    # Limpiar la entrada y desactivar el botón mientras se procesa
    entrada_usuario.delete(0, tk.END)
    boton_enviar.config(state=tk.DISABLED, text="Pensando...")

    try:
        # Combinar el prompt base con la pregunta actual
        prompt_completo = PROMPT_BASE + pregunta_usuario

        # Enviar a la API de Gemini
        response = model.generate_content(prompt_completo)

        # --- 3. Manejo de la respuesta (simulando JSON) ---
        # La biblioteca google-generativeai maneja el JSON internamente. [cite: 8, 29]
        # Extraemos la parte de texto de la respuesta, que es lo que nos interesa. [cite: 78, 123]
        # Esto es equivalente a procesar un JSON y sacar el valor de la clave 'text'.
        respuesta_ia = response.text

        # Mostrar la respuesta del asistente [cite: 55, 83]
        texto_chat.config(state=tk.NORMAL)
        texto_chat.insert(tk.END, f"Asistente: {respuesta_ia}\n\n")
        texto_chat.config(state=tk.DISABLED)
        # Mover el scroll al final
        texto_chat.see(tk.END)

    except Exception as e:
        # Manejo básico de errores
        texto_chat.config(state=tk.NORMAL)
        texto_chat.insert(tk.END, f"Asistente: Lo siento, ocurrió un error: {e}\n\n")
        texto_chat.config(state=tk.DISABLED)
        texto_chat.see(tk.END)

    finally:
        # Reactivar el botón de enviar
        boton_enviar.config(state=tk.NORMAL, text="Enviar")  # [cite: 56]


# --- 4. Configuración de la Interfaz Gráfica (Tkinter) --- [cite: 5, 12, 19]

# Ventana principal
ventana = tk.Tk()
ventana.title("Asistente de Peluquería IA")  # [cite: 80]
ventana.geometry("500x600")

# Frame principal
frame_principal = tk.Frame(ventana, padx=10, pady=10)
frame_principal.pack(fill=tk.BOTH, expand=True)

# Título
etiqueta_titulo = tk.Label(frame_principal, text="Asistente de Peluquería Brillo Estelar",
                           font=("Helvetica", 16, "bold"))
etiqueta_titulo.pack(pady=5)

# Área de chat (Salida de respuestas) [cite: 55]
texto_chat = scrolledtext.ScrolledText(frame_principal, wrap=tk.WORD, state=tk.DISABLED, font=("Helvetica", 11))
texto_chat.pack(padx=5, pady=5, fill=tk.BOTH, expand=True)

# Frame para la entrada del usuario
frame_entrada = tk.Frame(frame_principal)
frame_entrada.pack(fill=tk.X, pady=5)

# Cuadro de texto para la pregunta [cite: 53, 54]
entrada_usuario = tk.Entry(frame_entrada, font=("Helvetica", 11), width=40)
entrada_usuario.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))

# Botón de Enviar [cite: 56]
boton_enviar = tk.Button(frame_entrada, text="Enviar", command=enviar_consulta, font=("Helvetica", 10, "bold"))
boton_enviar.pack(side=tk.RIGHT)

# Añadir un saludo inicial [cite: 81]
texto_chat.config(state=tk.NORMAL)
texto_chat.insert(tk.END,
                  "Asistente: ¡Hola! Soy el asistente de la panaderia Colocate con pan. Escribe tu pregunta abajo y presiona 'Enviar'.\n\n")
texto_chat.config(state=tk.DISABLED)

# Iniciar el bucle de la aplicación
ventana.mainloop()