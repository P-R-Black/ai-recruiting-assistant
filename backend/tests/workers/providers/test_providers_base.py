import pytest

from app.workers.providers.base import BaseAIProvider


def test_base_provider_cannot_be_instantiated():
    with pytest.raises(TypeError):
        BaseAIProvider()