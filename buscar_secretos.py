"""Patrones basicos para detectar posibles secretos en texto."""

import re

CLAVE_GOOGLE = re.compile(r"\bAIza[0-9A-Za-z\-_]{35}\b")
ASIGNACION = re.compile(
    r"\b[A-Z][A-Z0-9_]*(?:KEY|TOKEN|SECRET|PASSWORD|PASS|API_KEY)\b\s*=\s*['\"]?[A-Za-z0-9_\-\.]{6,}['\"]?"
)

