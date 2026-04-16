# 📲 WhatsApp Bot – EPRE

[![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Selenium](https://img.shields.io/badge/Selenium-automation-43B02A?logo=selenium&logoColor=white)](https://www.selenium.dev/)
[![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?logo=windows)](https://www.microsoft.com/windows)

Herramienta de automatización desarrollada para el **Ente Provincial Regulador de la Electricidad (EPRE)**. Permite enviar notificaciones de WhatsApp personalizadas de forma masiva a usuarios del servicio eléctrico, a partir de una lista en Excel.

Versión simplificada del [bot para estudio contable](https://github.com/RafaelBarchiesi/whatsapp-estudio-contable) — sin adjunto de archivos y con lógica de envío más eficiente.

---

## ⚙️ ¿Qué hace?

1. Lee una lista de usuarios desde un archivo Excel (`usuarios.xlsx`)
2. Pregunta via interfaz gráfica qué segmento de usuarios contactar y qué datos incluir en el mensaje
3. Se conecta a una sesión de Chrome ya abierta con WhatsApp Web
4. Envía un mensaje de texto personalizado a cada usuario

---

## 📂 Estructura del proyecto

```
/
├── enviar_mensaje.py       # Script principal
├── abri_chrome.bat         # Abre Chrome en modo debug (ejecutar primero)
├── usuarios_ejemplo.csv    # Ejemplo de estructura del Excel
└── usuarios.xlsx           # Tu archivo real (no incluido en el repo)
```

---

## 🛠 Tecnologías

| Librería | Uso |
|---|---|
| `Selenium` | Automatización de WhatsApp Web |
| `webdriver-manager` | Gestión automática del ChromeDriver |
| `Pandas` | Lectura y filtrado del Excel |
| `tkinter` | Interfaz gráfica para configurar el envío |

---

## ▶️ Cómo usarlo

### 1. Instalá las dependencias
```bash
pip install selenium webdriver-manager pandas openpyxl
```

### 2. Preparás el Excel
Creá un archivo `usuarios.xlsx` con estas columnas:

| Celular | Frecuencia | Nombre | Estado | Vencimiento |
|---|---|---|---|---|
| 5491112345678 | alta | Juan García | Deuda pendiente | 30/04/2025 |

- El número debe incluir código de país (sin `+`): `549` para Argentina
- Podés agregar las columnas que necesites — el script te pregunta cuáles incluir

### 3. Abrís Chrome en modo debug
```
Doble click en abri_chrome.bat
```
Escaneás el QR de WhatsApp Web. **Solo la primera vez.**

### 4. Ejecutás el script
```bash
python enviar_mensaje.py
```

---

## 🔄 Diferencias con el bot del estudio contable

| Característica | Estudio contable | EPRE |
|---|---|---|
| Adjunto de PDFs | ✅ Sí | ❌ No |
| Segmentación por frecuencia | ✅ Sí | ✅ Sí |
| Mensajes multilínea | ❌ No | ✅ Sí |
| Interfaz gráfica | ✅ Sí | ✅ Sí |

---

## ⚠️ Consideraciones

- Funciona en **Windows**
- Requiere tener Chrome instalado
- El archivo `usuarios.xlsx` real **no se sube al repo** por privacidad

---

## 👤 Autor

**Rafael Barchiesi** — Desarrollado para el EPRE (Ente Provincial Regulador de la Electricidad).
