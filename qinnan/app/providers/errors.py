from __future__ import annotations


class ModelNotConfiguredError(RuntimeError):
    pass


class ProviderCallError(RuntimeError):
    pass


class JobCancelledError(RuntimeError):
    pass
