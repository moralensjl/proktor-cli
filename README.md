# 🛡️ Proktor CLI
**La navaja suiza para la gestión e instalación de distribuciones Linux.**

Proktor es una potente herramienta de línea de comandos diseñada para simplificar la vida de los entusiastas de Linux. Con Proktor, puedes listar, descargar e instalar distribuciones populares directamente en tu hardware, gestionando automáticamente la escritura en disco y la seguridad en la detección de medios.

## 🚀 Características
- **Descargas Inteligentes:** Gestión de ISOs con barras de progreso en tiempo real gracias a `tqdm`.
- **Detección Automática:** Encuentra discos físicos de forma segura para evitar formatear tu sistema operativo por error.
- **Instalación Directa:** Escribe imágenes en discos físicos (USB/SSD externos) utilizando el motor de `dd`.
- **Interfaz Intuitiva:** Comandos claros y organizados mediante la librería `click`.

## 📦 Instalación

Para instalar Proktor de forma local y en modo desarrollo en tu sistema:

1. **Clonar el repositorio:**
   ```bash
   git clone [https://github.com/tu-usuario/proktor-cli.git](https://github.com/tu-usuario/proktor-cli.git)
   cd proktor-cli
   
2. **Instalar en modo desarrollo:**
    ```bash
    pip install -e .
   

## 🛠️ Cómo usar Proktor
1. **Ver distribuciones disponibles:**

    ```bash
    proktor list-distros.

2. **Descargar una imagen ISO (Ejemplo: Fedora):**

    ```bash
    proktor download fedora
   

3. Instalar en un disco (Requiere sudo):
    ```bash
    sudo proktor install --iso fedora.iso
   

## 📄 Licencia
Este proyecto está bajo la Licencia MIT. Consulta el archivo LICENSE para más detalles.

**Desarrollado por Moralens Jean-Louis**