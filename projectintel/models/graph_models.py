from dataclasses import dataclass, field


@dataclass
class DependencyGraph:
    graph: dict[str, list[str]] = field(default_factory=dict)


@dataclass
class ReverseDependencyGraph:
    graph: dict[str, list[str]] = field(default_factory=dict)


@dataclass
class CallGraph:
    graph: dict[str, list[str]] = field(default_factory=dict)


@dataclass
class ReverseCallGraph:
    graph: dict[str, list[str]] = field(default_factory=dict)


@dataclass
class ExecutionGraph:
    graph: dict[str, list[str]] = field(default_factory=dict)