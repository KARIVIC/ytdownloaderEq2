import tkinter as tk
from tkinter import messagebox
from yt_dlp import YoutubeDL

def descargar():
    url = entry_url.get()
    opcion = opcion_var.get()

    if not url.strip():
        messagebox.showerror("Error", "Por favor pega un link de YouTube.")
        return

    try:
        if opcion == "audio":
            ydl_opts = {
                'format': 'bestaudio/best',
                'outtmpl': '%(title)s.%(ext)s',
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
            }
        else:
            ydl_opts = {
                'format': 'best',
                'outtmpl': '%(title)s.%(ext)s',
            }

        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        messagebox.showinfo("Éxito", "✅ Descarga completada con éxito!")

    except Exception as e:
        messagebox.showerror("Error", f"Ocurrió un error: {e}")

# Crear ventana
ventana = tk.Tk()
ventana.title("YouTube Downloader")
ventana.geometry("400x200")

# Etiqueta
label = tk.Label(ventana, text="Pega el link de YouTube:", font=("Arial", 12))
label.pack(pady=10)

# Caja de texto
entry_url = tk.Entry(ventana, width=50)
entry_url.pack(pady=5)

# Opciones
opcion_var = tk.StringVar(value="video")
rb1 = tk.Radiobutton(ventana, text="Video 🎥", variable=opcion_var, value="video")
rb2 = tk.Radiobutton(ventana, text="Audio 🎶 (MP3)", variable=opcion_var, value="audio")
rb1.pack()
rb2.pack()

# Botón
btn = tk.Button(ventana, text="Descargar", command=descargar, bg="green", fg="white")
btn.pack(pady=20)

ventana.mainloop()
