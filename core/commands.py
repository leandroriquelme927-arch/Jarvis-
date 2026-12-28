"""Comandos locais disponíveis na V1."""

from datetime import datetime


HELP_TEXT = """Comandos disponíveis:
  /ajuda  - mostra esta lista
  /hora   - mostra a hora local do dispositivo
  /sobre  - mostra informações do assistente
  /limpar - limpa a tela do terminal
  /sair   - encerra o Jarvis

Digite qualquer outra mensagem para conversar.
"""


def get_local_time() -> str:
    """Retorna data e hora local configuradas no dispositivo."""
    return datetime.now().astimezone().strftime("%d/%m/%Y %H:%M:%S %Z")


def get_about_text(name: str, version: str, language: str) -> str:
    """Monta um resumo da versão atual."""
    return (
        f"{name} versão {version}\n"
        f"Idioma: {language}\n"
        "Modo: terminal local, sem conexão com modelo de IA nesta versão."
    )


def handle_command(command: str, name: str, version: str, language: str) -> str:
    """Processa somente os comandos explicitamente permitidos."""
    normalized = command.strip().lower()

    if normalized == "/ajuda":
        return HELP_TEXT
    if normalized == "/hora":
        return f"Hora local: {get_local_time()}"
    if normalized == "/sobre":
        return get_about_text(name, version, language)
    if normalized == "/limpar":
        return "__CLEAR__"
    if normalized in {"/sair", "/exit", "/quit"}:
        return "__EXIT__"

    return ""
