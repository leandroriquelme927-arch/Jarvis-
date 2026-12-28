"""Lógica principal da primeira versão do Jarvis."""

import os

from config.settings import (
    ASSISTANT_NAME,
    LANGUAGE,
    NICKNAME,
    VERSION,
    WELCOME_MESSAGE,
)
from core.commands import handle_command


class JarvisAssistant:
    """Assistente local simples, executado pelo terminal."""

    def __init__(self) -> None:
        self.name = ASSISTANT_NAME
        self.nickname = NICKNAME
        self.version = VERSION
        self.language = LANGUAGE

    def respond(self, message: str) -> str:
        """Gera uma resposta inicial sem depender de serviços externos."""
        cleaned = message.strip()

        if not cleaned:
            return "Não recebi uma mensagem. Pode escrever novamente."

        lowered = cleaned.casefold()

        if any(greeting in lowered for greeting in ("oi", "olá", "ola", "bom dia", "boa tarde", "boa noite")):
            return "Olá! Estou funcionando. O que vamos fazer hoje?"

        if "seu nome" in lowered or "quem é você" in lowered or "quem e voce" in lowered:
            return f"Sou {self.name}, também conhecido como {self.nickname}."

        return (
            "Recebi sua mensagem, mas meu módulo de IA ainda não foi conectado. "
            "Por enquanto consigo executar os comandos locais. Digite /ajuda."
        )

    def start(self) -> None:
        """Inicia o ciclo de conversa no terminal."""
        print("=" * 48)
        print(f"{self.name} v{self.version} — Assistente pessoal")
        print("=" * 48)
        print(WELCOME_MESSAGE)
        print("Digite /ajuda para ver os comandos.\n")

        while True:
            try:
                message = input("Você > ").strip()
            except (EOFError, KeyboardInterrupt):
                print(f"\n{self.name} > Encerrando com segurança. Até a próxima.")
                break

            if message.startswith("/"):
                result = handle_command(
                    message,
                    self.name,
                    self.version,
                    self.language,
                )

                if result == "__EXIT__":
                    print(f"{self.name} > Encerrando. Até a próxima!")
                    break
                if result == "__CLEAR__":
                    os.system("cls" if os.name == "nt" else "clear")
                    continue
                if result:
                    print(f"\n{self.name} > {result}")
                    continue

            print(f"\n{self.name} > {self.respond(message)}")
