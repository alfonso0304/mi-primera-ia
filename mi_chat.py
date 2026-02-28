import tkinter as tk
from google import genai

try:
    cliente = genai.Client(api_key='[gemini-api-key]')
    sesion_chat = cliente.chats.create(model="gemini-3-flash-preview")
except Exception as e:
    print(f'Error critico al conectar con la IA: {e}')

def enviar_mensaje(event=None):
    mensaje_usuario = entrada_texto.get().strip()

    if mensaje_usuario == '':
        return
    

    caja_chat.insert(tk.END,f'TU: {mensaje_usuario}\n')
    entrada_texto.delete(0, tk.END)
    ventana.update()

    try:

        caja_chat.insert(tk.END, 'gemini esta pensando...\n:')
        ventana.update()

        respuesta = sesion_chat.send_message(mensaje_usuario)

        caja_chat.delete('end-2l', tk.END)

        caja_chat.insert(tk.END, f'\n gemini:{respuesta.text}\n\n')

    except Exception as e:
        caja_chat.insert(tk.END, f'uy, algo fallo:{e}\n\n')
        caja_chat.see(tk.END)

ventana = tk.Tk()
ventana.title('Mi asistente virtual 2.0')
ventana. geometry('550x650')
ventana.config(bg='#2b2b2b')

caja_chat = tk.Text(ventana, bg='#1e1e1e', fg='white', font=('helvetica', 11), wrap=tk.WORD, padx= 15, pady=15)
caja_chat.pack(expand=True, fill=tk.BOTH, padx=10, pady=10 )

marco_inferior = tk.Frame(ventana, bg= '#2b2b2b')
marco_inferior.pack(fill=tk.X, padx= 10, pady=10)


entrada_texto = tk.Entry(marco_inferior, font=('helvetica', 12), bg= '#3c3c3c', fg ='white', insertbackground='white')
entrada_texto.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0,10),ipady=8)

boton_enviar = tk.Button(marco_inferior, text='Enviar', bg= '#4CAF50', fg='white',font=('helvetica' ,10, 'bold'), command=enviar_mensaje)
boton_enviar.pack(side=tk.RIGHT, ipadx=15, ipady=6)
ventana.bind('<Return>', enviar_mensaje)

ventana.mainloop()