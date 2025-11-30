# -*- coding: utf-8 -*-
# Patched: Only import Qwen models to avoid transformers 4.57+ registration conflicts
# See: https://github.com/OpenSparseLLMs/Linearization - LigerGLA has config_class mismatch

__all__ = []

# Qwen2 GLA - for pre-trained Liger-Qwen2.5-GLA-7B
try:
    from liger.models.liger_qwen2_gla import LigerQwen2GLAConfig, LigerQwen2GLAForCausalLM, LigerQwen2GLAModel
    __all__.extend(['LigerQwen2GLAConfig', 'LigerQwen2GLAForCausalLM', 'LigerQwen2GLAModel'])
except Exception as e:
    import warnings
    warnings.warn(f"Failed to import liger_qwen2_gla: {e}")

# Qwen3 GLA - for custom linearization
try:
    from liger.models.liger_qwen3_gla import LigerQwen3GLAConfig, LigerQwen3GLAForCausalLM, LigerQwen3GLAModel
    __all__.extend(['LigerQwen3GLAConfig', 'LigerQwen3GLAForCausalLM', 'LigerQwen3GLAModel'])
except Exception as e:
    import warnings
    warnings.warn(f"Failed to import liger_qwen3_gla: {e}")