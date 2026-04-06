"""Gerenciador de módulos do sistema.

Cada módulo possui manifesto, dependências e classe principal.
O carregamento acontece por configuração, não por comentário no código.
"""

from __future__ import annotations

from dataclasses import dataclass
from importlib import import_module
from typing import Any

from core.app_context import AppContext


@dataclass(slots=True)
class LoadedModule:
    """Representa um módulo carregado em memória."""

    module_id: str
    manifest: dict[str, Any]
    instance: Any


class ModuleManager:
    """Descobre, valida e inicializa módulos ativos."""

    def __init__(self, context: AppContext) -> None:
        self.context = context
        self.loaded_modules: dict[str, LoadedModule] = {}

    def load_enabled_modules(self) -> None:
        """Carrega todos os módulos ativos definidos na configuração."""
        enabled_flags = self.context.settings.get("modulos", {})
        for module_id, enabled in enabled_flags.items():
            if not enabled:
                self.context.logger.info("Módulo desativado por configuração: %s", module_id)
                continue
            self._load_single_module(module_id)

    def _load_single_module(self, module_id: str) -> None:
        """Carrega um módulo e suas dependências recursivamente."""
        if module_id in self.loaded_modules:
            return

        manifest_module = import_module(f"modules.{module_id}.manifest")
        manifest: dict[str, Any] = manifest_module.MODULO

        for dependency in manifest.get("dependencias", []):
            dependency_enabled = self.context.settings.get("modulos", {}).get(dependency, False)
            if not dependency_enabled:
                raise RuntimeError(
                    f"O módulo '{module_id}' depende de '{dependency}', mas ele está desativado."
                )
            self._load_single_module(dependency)

        module_path, class_name = manifest["classe"].split(":")
        module_class = getattr(import_module(module_path), class_name)
        module_instance = module_class(context=self.context, manifest=manifest)
        module_instance.bootstrap()

        self.loaded_modules[module_id] = LoadedModule(
            module_id=module_id,
            manifest=manifest,
            instance=module_instance,
        )
        self.context.logger.info("Módulo carregado com sucesso: %s", module_id)

    def list_loaded_modules(self) -> list[str]:
        """Lista os identificadores dos módulos carregados."""
        return list(self.loaded_modules.keys())

    def get_module(self, module_id: str) -> Any:
        """Devolve a instância de um módulo já carregado."""
        if module_id not in self.loaded_modules:
            raise KeyError(f"Módulo não carregado: {module_id}")
        return self.loaded_modules[module_id].instance
