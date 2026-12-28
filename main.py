"""Ponto de entrada do JARVIS."""

from core.assistant import JarvisAssistant
from config.settings import ASSISTANT_NAME, VERSION


def main() -> None:
    assistant = JarvisAssistant()
    assistant.start()


if __name__ == "__main__":
    main()
