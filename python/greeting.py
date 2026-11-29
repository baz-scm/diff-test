from abc import ABC, abstractmethod
from dataclasses import dataclass, field


@dataclass
class GreetingConfig:
    prefix: str = "Hello"
    suffix: str = "!"
    uppercase: bool = False
    repeat: int = 1
    separator: str = " "
    locale: str = "en"
    trailing_newline: bool = False
    extra_options: dict = field(default_factory=dict)


class BaseGreeter(ABC):
    @abstractmethod
    def greet(self, name: str) -> str: ...


class ConfigurableGreeter(BaseGreeter):
    def __init__(self, config: GreetingConfig) -> None:
        self.config = config

    def greet(self, name: str) -> str:
        if not isinstance(name, str):
            raise TypeError("name must be a string")
        if self.config.repeat < 0:
            raise ValueError("repeat must not be negative")
        text = f"{self.config.prefix}{self.config.separator}{name}{self.config.suffix}"
        if self.config.uppercase:
            text = text.upper()
        return self.config.separator.join([text] * self.config.repeat)


class GreeterFactory:
    _registry: dict[str, type[BaseGreeter]] = {"configurable": ConfigurableGreeter}

    @classmethod
    def create(cls, kind: str = "configurable", config: GreetingConfig | None = None) -> BaseGreeter:
        greeter_cls = cls._registry.get(kind)
        if greeter_cls is None:
            raise KeyError(f"unknown greeter: {kind}")
        return greeter_cls(config or GreetingConfig())


def main() -> None:
    greeter = GreeterFactory.create()
    print(greeter.greet("world"))


if __name__ == "__main__":
    main()
