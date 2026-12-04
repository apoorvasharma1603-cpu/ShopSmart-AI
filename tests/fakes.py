import json
from types import SimpleNamespace


def reply(content=None, calls=None):
    """Build a fake model reply in the same shape the real one has."""
    return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=content, tool_calls=calls))])


def call(call_id, name, arguments):
    """Build one fake tool request from the model."""
    return SimpleNamespace(id=call_id, function=SimpleNamespace(name=name, arguments=json.dumps(arguments)))


class FakeClient:
    """Hands back a scripted list of replies, one for each request, and remembers what it was sent."""

    def __init__(self, replies):
        self.replies = list(replies)
        self.requests = []  # the messages sent with each request
        self.calls = []     # every keyword argument sent with each request (tools and so on)
        self.chat = SimpleNamespace(completions=SimpleNamespace(create=self.create))

    def create(self, **kwargs):
        self.calls.append(kwargs)
        self.requests.append(json.loads(json.dumps(kwargs["messages"])))
        return self.replies.pop(0)
