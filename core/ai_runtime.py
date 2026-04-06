"""Motor central de IA assistida.

Nesta versão inicial, a IA usa combinação de:
- regras bilíngues
- heurísticas simples
- score de confiança

No futuro, este mesmo ponto poderá chamar provedores externos,
RAG, modelos locais e políticas por tenant.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from logging import Logger
from typing import Any


@dataclass(slots=True)
class AIResult:
    """Resultado padronizado devolvido pelo motor de IA."""

    task: str
    output: dict[str, Any]
    confidence: float
    source: str


class AIRuntime:
    """Motor central de IA para classificação, extração e sugestões."""

    def __init__(self, enabled: bool, confidence_threshold: float, logger: Logger) -> None:
        self.enabled = enabled
        self.confidence_threshold = confidence_threshold
        self.logger = logger

    def classify_message(self, subject: str, body: str) -> AIResult:
        """Classifica a mensagem com base em assunto e corpo."""
        text = f"{subject}\n{body}".lower().strip()

        rules = [
            ("orcamento", ["orçamento", "orcamento", "quote", "見積", "budget"]),
            ("financeiro", ["fatura", "boleto", "invoice", "請求", "pagamento"]),
            ("reclamacao", ["reclamação", "reclamacao", "claim", "苦情", "problema"]),
            ("lead_escolar", ["aula teste", "matrícula", "matricula", "trial", "体験", "curso"]),
            ("pedido", ["pedido", "order", "注文", "comprar"]),
            ("suporte", ["erro", "suporte", "support", "サポート"]),
        ]

        for category, tokens in rules:
            if any(token in text for token in tokens):
                result = AIResult(
                    task="classify_message",
                    output={"category": category},
                    confidence=0.92,
                    source="regras_bilingues",
                )
                self.logger.info("IA classificou mensagem como '%s'", category)
                return result

        return AIResult(
            task="classify_message",
            output={"category": "analise_manual"},
            confidence=0.45,
            source="fallback_core",
        )

    def extract_entities(self, subject: str, body: str) -> AIResult:
        """Extrai entidades simples da mensagem."""
        text = f"{subject}\n{body}"
        email_match = re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text)
        phone_match = re.search(r"\+?\d[\d\s\-()]{7,}\d", text)
        name_match = re.search(r"(?:Meu nome é|Meu nome e|Name:|Nome:|名前[:：]?)[ \t]*([^\n,]+)", text, re.IGNORECASE)

        output = {
            "nome": name_match.group(1).strip() if name_match else None,
            "email": email_match.group(0) if email_match else None,
            "telefone": phone_match.group(0) if phone_match else None,
        }
        confidence = 0.90 if any(output.values()) else 0.40
        return AIResult(
            task="extract_entities",
            output=output,
            confidence=confidence,
            source="regex_core",
        )

    def suggest_next_action(self, category: str, confidence: float) -> AIResult:
        """Sugere próxima ação operacional para a mensagem."""
        if confidence < self.confidence_threshold:
            action = "revisao_manual"
        elif category in {"orcamento", "lead_escolar", "pedido"}:
            action = "criar_lead"
        elif category in {"financeiro"}:
            action = "encaminhar_financeiro"
        elif category in {"reclamacao", "suporte"}:
            action = "abrir_atendimento"
        else:
            action = "revisao_manual"

        return AIResult(
            task="suggest_next_action",
            output={"action": action},
            confidence=max(confidence, 0.60),
            source="politica_operacional",
        )
