
import os
import subprocess
import sys

venv_dir = os.path.join(os.getcwd(), "venv")
requirements_file = "requirements.txt"

# Cria o ambiente virtual sempre como 'venv' dentro do projeto
if not os.path.exists(venv_dir):
    subprocess.check_call([sys.executable, "-m", "venv", venv_dir])
    print(f"Ambiente virtual criado em: {venv_dir}")
else:
    print(f"Ambiente virtual já existe em: {venv_dir}")

# Instala as dependências
if os.name == "nt":
    pip_path = os.path.join(venv_dir, "Scripts", "pip.exe")
    activate_cmd = f"{venv_dir}\\Scripts\\Activate.ps1"
    activate_hint = f"Para ativar a venv: {venv_dir}\\Scripts\\Activate.ps1"
else:
    pip_path = os.path.join(venv_dir, "bin", "pip")
    activate_cmd = f"source {venv_dir}/bin/activate"
    activate_hint = f"Para ativar a venv: source {venv_dir}/bin/activate"

if os.path.exists(requirements_file):
    subprocess.check_call([pip_path, "install", "-r", requirements_file])
    print(f"Dependências instaladas a partir de {requirements_file}")
else:
    print(f"Arquivo {requirements_file} não encontrado. Nenhuma dependência instalada.")

# Tenta ativar a venv automaticamente (só funciona se rodar no terminal interativo)
print("\n---")
print(activate_hint)
try:
    if os.name == "nt":
        subprocess.run(["powershell", "-NoExit", "-Command", activate_cmd])
    else:
        subprocess.run(["bash", "-c", activate_cmd])
except Exception as e:
    print(f"Não foi possível ativar automaticamente: {e}")
