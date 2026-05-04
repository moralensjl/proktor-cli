import click
import os
import subprocess
import requests
import psutil
from tqdm import tqdm

# Configuración de las distros disponibles
DISTROS = {
    "fedora": "https://download.fedoraproject.org/pub/fedora/linux/releases/40/Workstation/x86_64/iso/Fedora-Workstation-Live-x86_64-40-1.1.iso",
    "ubuntu": "https://releases.ubuntu.com/24.04/ubuntu-24.04-desktop-amd64.iso",
    "linux-mint": "https://mirrors.layeronline.com/linuxmint/stable/21.3/linuxmint-21.3-cinnamon-64bit.iso"
}

def get_external_disks():
    """Retorna una lista de discos físicos detectados."""
    disks = []
    for dp in psutil.disk_partitions():
        if 'loop' not in dp.device and 'snap' not in dp.device:
            # Limpiamos el nombre para obtener el disco base (ej: /dev/sdb en lugar de /dev/sdb1)
            drive = dp.device.rstrip('1234567890')
            if drive not in disks:
                disks.append(drive)
    return disks

@click.group()
def cli():
    """Proktor CLI - Gestor de Distribuciones Linux y Herramienta de Instalación."""
    pass

@cli.command()
def list_distros():
    """Muestra las distribuciones disponibles para descargar."""
    click.echo("🌟 Distribuciones soportadas por Proktor:")
    for name in DISTROS.keys():
        click.echo(f"  - {name}")

@cli.command()
@click.argument('name')
def download(name):
    """Descarga la ISO de la distro seleccionada."""
    name = name.lower()
    if name not in DISTROS:
        click.echo(f"❌ Error: La distro '{name}' no está en la base de datos.")
        return

    url = DISTROS[name]
    filename = f"{name}.iso"

    click.echo(f"📥 Iniciando descarga de {name}...")

    response = requests.get(url, stream=True)
    total_size = int(response.headers.get('content-length', 0))

    with open(filename, "wb") as f, tqdm(
            total=total_size, unit='B', unit_scale=True, desc=filename
    ) as bar:
        for data in response.iter_content(chunk_size=1024):
            f.write(data)
            bar.update(len(data))

    click.echo(f"\n✅ Descarga completada: {filename}")

@cli.command()
@click.option('--iso', help='Ruta del archivo ISO descargado', required=True)
def install(iso):
    """Instala la ISO en un disco detectado automáticamente (Requiere sudo)."""
    if os.getuid() != 0:
        click.echo("❌ Error: Este comando debe ejecutarse con 'sudo'.")
        return

    if not os.path.exists(iso):
        click.echo(f"❌ Error: No se encuentra el archivo {iso}")
        return

    disks = get_external_disks()
    if not disks:
        click.echo("❌ No se detectaron discos disponibles.")
        return

    click.echo("\n💾 Discos detectados:")
    for i, d in enumerate(disks):
        click.echo(f"{i}. {d}")

    choice = click.prompt("\nSelecciona el número del disco de destino", type=int)

    if 0 <= choice < len(disks):
        target_drive = disks[choice]
        click.confirm(f"⚠️ ¡PELIGRO! Se borrará TODO en {target_drive}. ¿Continuar?", abort=True)

        try:
            click.echo(f"⚙️ Escribiendo {iso} en {target_drive}...")
            subprocess.run(["dd", f"if={iso}", f"of={target_drive}", "bs=4M", "status=progress", "conv=fdatasync"], check=True)
            click.echo("\n✨ Instalación completada con éxito. ¡Ya puedes reiniciar!")
        except Exception as e:
            click.echo(f"❌ Error durante la instalación: {e}")
    else:
        click.echo("Opcion no válida.")

if __name__ == '__main__':
    cli()