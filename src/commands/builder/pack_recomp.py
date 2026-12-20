import os
import zipfile
from typing import Optional
import typer
from rich.console import Console

from config.config import settings, ROOT_DIR


PATCH_PATH = os.path.join(ROOT_DIR, settings.FOLDERS.patch_folder_name)
XXX_FILES = settings.FILES.xxx_files
DEFAULT_OUTPUT = os.path.join(ROOT_DIR, settings.FILES.recomp_zip_file)

console = Console()
app = typer.Typer(
    help=settings.TYPER.PACK_RECOMP.help
)


@app.command(
    'pack-recomp',
    help=settings.TYPER.PACK_RECOMP.help
)
def pack_recomp_command(
    output: str = typer.Option(
        DEFAULT_OUTPUT,
        '--output',
        '-o',
        help='Caminho do arquivo .zip de saída.'
    ),
    po_file: str = typer.Option(
        '',
        '--po',
        help='Caminho opcional para um catálogo pt-BR.po (USRDIR/PATCH/DOD3RECOMP/pt-BR.po).'
    )
):
    console.rule(settings.CLI.PACK_RECOMP.rule)

    try:
        with console.status(settings.CLI.PACK_RECOMP.status, spinner='moon'):
            pack_recomp_zip(output, po_file or None)

        console.print(settings.CLI.PACK_RECOMP.finish)
    except Exception as e:
        console.print(e)
        console.print(settings.CLI.PACK_RECOMP.failed)


def pack_recomp_zip(output_path: str, po_file: Optional[str] = None):
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    with zipfile.ZipFile(output_path, 'w', compression=zipfile.ZIP_DEFLATED) as archive:
        for filename in XXX_FILES:
            src = os.path.join(PATCH_PATH, filename)
            if not os.path.isfile(src):
                raise FileNotFoundError(f'Arquivo de tradução não encontrado: {src}')
            archive.write(src, f'USRDIR/PATCH/SQEX03GAME/COOKEDPS3/{filename}')

        if po_file:
            if not os.path.isfile(po_file):
                raise FileNotFoundError(f'Catálogo .po não encontrado: {po_file}')
            archive.write(po_file, 'USRDIR/PATCH/DOD3RECOMP/pt-BR.po')
