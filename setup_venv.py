import os
import subprocess
import sys

venv_dir = "venv"
requirements_file = "requirements.txt"

# Cria o ambiente virtual
if not os.path.exists(venv_dir):
    subprocess.check_call([sys.executable, "-m", "venv", venv_dir])
    print(f"Ambiente virtual criado em: {venv_dir}")
else:
    print(f"Ambiente virtual já existe em: {venv_dir}")

# Instala as dependências
if os.name == "nt":
    pip_path = os.path.join(venv_dir, "Scripts", "pip.exe")
else:
    pip_path = os.path.join(venv_dir, "bin", "pip")

if os.path.exists(requirements_file):
    subprocess.check_call([pip_path, "install", "-r", requirements_file])
    print(f"Dependências instaladas a partir de {requirements_file}")
else:
    print(f"Arquivo {requirements_file} não encontrado. Nenhuma dependência instalada.")
