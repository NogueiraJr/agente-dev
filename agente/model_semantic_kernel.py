"""Uso do Semantic Kernel Python (adapter de exemplo).

Este módulo mostra como usar o Semantic Kernel com o Ollama,
que expõe um endpoint OpenAI-compatible em /v1.
"""
from __future__ import annotations

import asyncio
from openai import AsyncOpenAI
from semantic_kernel import Kernel
from semantic_kernel.connectors.ai.open_ai import OpenAIChatCompletion
from semantic_kernel.prompt_template import PromptTemplateConfig
from semantic_kernel.prompt_template.input_variable import InputVariable


def summarize_with_semantic_kernel(text: str, base_url: str) -> str:
    """Resume o texto usando Semantic Kernel e o endpoint OpenAI-compatible do Ollama.

    Args:
        text: Texto a resumir.
        base_url: Base URL do Ollama (ex.: http://127.0.0.1:11434/v1).

    Returns:
        Resumo gerado.
    """
    kernel = Kernel()
    openai_client = AsyncOpenAI(api_key="fake-key", base_url=base_url)
    kernel.add_service(
        OpenAIChatCompletion(
            service_id="default",
            ai_model_id="qwen2.5-coder:3b",
            async_client=openai_client,
        )
    )
    service_id = "default"
    settings = kernel.get_prompt_execution_settings_from_service_id(service_id)
    settings.max_tokens = 500
    settings.temperature = 0.5

    prompt = "Resuma o seguinte texto de forma concisa:\n\n" + text
    template_config = PromptTemplateConfig(
        template=prompt,
        name="summarize",
        template_format="semantic-kernel",
        input_variables=[InputVariable(name="text", description="Texto", is_required=True)],
        execution_settings=settings,
    )
    func = kernel.add_function(
        function_name="summarize",
        plugin_name="summ",
        prompt_template_config=template_config,
    )

    async def run() -> str:
        result = await kernel.invoke(func)
        return str(result)

    return asyncio.run(run())
