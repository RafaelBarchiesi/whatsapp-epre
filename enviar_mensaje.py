import time
import pandas as pd
import os
import sys
import tkinter as tk
from tkinter import simpledialog
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# --- Rutas (relativas al directorio del script) ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ruta_excel = os.path.join(BASE_DIR, "usuarios.xlsx")

# --- Preguntas iniciales ---
root = tk.Tk()
root.withdraw()

frecuencias_input = simpledialog.askstring(
    "Frecuencias", "¿A qué frecuencias querés enviar?\nEj: alta, media, baja"
)
if not frecuencias_input:
    sys.exit()
frecuencias = [f.strip().lower() for f in frecuencias_input.split(",")]

tipos_input = simpledialog.askstring(
    "Tipo de mensaje", "¿Qué columnas del Excel incluir en el mensaje?\nEj: nombre, estado, vencimiento"
)
if not tipos_input:
    sys.exit()
tipos_mensaje = [m.strip().lower() for m in tipos_input.split(",")]

# --- Leer Excel ---
df = pd.read_excel(ruta_excel)
df = df[df["Frecuencia"].str.lower().str.strip().isin(frecuencias)]
if df.empty:
    print("No hay usuarios con esas frecuencias.")
    sys.exit()

# --- Conexión a Chrome ya abierto (ver abri_chrome.bat) ---
DEBUG_PORT = 9223
opts = Options()
opts.add_experimental_option("debuggerAddress", f"127.0.0.1:{DEBUG_PORT}")
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=opts)


# --- Función de envío ---
def enviar_mensaje(numero, mensaje):
    try:
        driver.get(f"https://web.whatsapp.com/send?phone={numero}")
        wait = WebDriverWait(driver, 20)

        caja = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='main']/footer//p")))
        for linea in mensaje.split("\n"):
            caja.send_keys(linea)
            caja.send_keys(Keys.SHIFT + Keys.ENTER)
        caja.send_keys(Keys.ENTER)

        time.sleep(3)
        print(f"[OK] {numero}")

    except Exception as e:
        print(f"[ERROR] {numero}: {e}")


# --- Loop de envío ---
for _, row in df.iterrows():
    numero = str(row["Celular"])
    partes = [
        str(row[t.title()])
        for t in tipos_mensaje
        if t.title() in row and pd.notna(row[t.title()])
    ]
    mensaje = " | ".join(partes) + "\nGracias, EPRE."

    enviar_mensaje(numero, mensaje)

# --- Cierre ---
driver.quit()
