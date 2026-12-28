"""Testes dos comandos disponíveis na V1."""

import unittest

from core.commands import get_about_text, handle_command


class CommandTests(unittest.TestCase):
    def test_help_command(self):
        result = handle_command("/ajuda", "JARVIS", "1.0.0", "pt-BR")
        self.assertIn("/hora", result)
        self.assertIn("/sair", result)

    def test_about_command(self):
        result = get_about_text("JARVIS", "1.0.0", "pt-BR")
        self.assertIn("1.0.0", result)
        self.assertIn("pt-BR", result)

    def test_exit_command(self):
        result = handle_command("/sair", "JARVIS", "1.0.0", "pt-BR")
        self.assertEqual(result, "__EXIT__")

    def test_unknown_command(self):
        result = handle_command("/comando-inexistente", "JARVIS", "1.0.0", "pt-BR")
        self.assertEqual(result, "")


if __name__ == "__main__":
    unittest.main()
