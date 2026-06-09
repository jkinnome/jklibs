"""
SCENERY
PART OF JK'S CUSTOM LIBRARIES

This library exists to allow to easily create scenes for text-based games.

Created by JK
Copyright 2026
"""

from abc import ABC, abstractmethod
from typing import Callable, Generic, TypeVar

EVENT_EXISTS: bool = False
try:
    from .eventbus import EventBus

    EVENT_EXISTS = True
except ModuleNotFoundError:
    print("scenery: EventMixin has been disabled.")

# T is bound to Scene, meaning T can be a Scene or any subclass.
# The string 'Scene' is a forward reference because Scene isn't defined yet.
T = TypeVar('T', bound='Scene')


class Scene(ABC):
    """
    Base class for all scenes. Override on_enter, on_exit, and run.
    """

    def __init__(self) -> None:
        super().__init__()
        self.manager: "SceneManager | None" = None  # set by manager on push

    def on_enter(self) -> None:
        """Called when this scene becomes active. Override for setup."""
        pass

    def on_exit(self) -> None:
        """Called when this scene is popped or replaced. Override for cleanup."""
        pass

    def on_pause(self) -> None:
        """Called when another scene is pushed on top of this one."""
        pass

    def on_resume(self) -> None:
        """Called when the scene above this one is popped."""
        pass

    @abstractmethod
    def run(self) -> None:
        """Main logic of the scene. Called by the manager."""
        pass


class SceneManager(Generic[T]):
    def __init__(self) -> None:
        self._stack: list[T] = []

    @property
    def current(self) -> T | None:
        return self._stack[-1] if self._stack else None

    def push(self, scene: T) -> None:
        """Push a new scene. Current scene is paused, not destroyed."""
        if self.current:
            self.current.on_pause()
        scene.manager = self
        self._stack.append(scene)
        scene.on_enter()

    def pop(self) -> None:
        """Remove the top scene and resume the one below it."""
        if not self._stack:
            return
        self._stack.pop().on_exit()
        if self.current:
            self.current.on_resume()

    def replace(self, scene: T) -> None:
        """Replace the current scene without keeping it in the stack."""
        if self._stack:
            self._stack.pop().on_exit()
        scene.manager = self
        self._stack.append(scene)
        scene.on_enter()

    def clear_and_push(self, scene: T) -> None:
        """Wipe the entire stack and start fresh. Good for 'return to main menu'."""
        while self._stack:
            self._stack.pop().on_exit()
        self.push(scene)

    def run(self) -> None:
        """Start the manager. Runs until the stack is empty."""
        while self._stack:
            self.current.run()

    def peek(self) -> T | None:
        """Returns the scene below the current one, without popping."""
        return self._stack[-2] if len(self._stack) >= 2 else None

    @property
    def depth(self) -> int:
        return len(self._stack)

    @property
    def history(self) -> list[type]:
        """Returns the class types of scenes in the stack, bottom to top."""
        return [type(s) for s in self._stack]


if EVENT_EXISTS:
    class EventMixin:
        """Add to a Scene subclass to get automatic subscription cleanup on exit."""

        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)  # passes args up the MRO chain
            self._subscriptions: list[tuple] = []

        def listen(self, bus: EventBus, event: str, handler: Callable) -> None:
            bus.subscribe(event, handler)
            self._subscriptions.append((bus, event, handler))

        def unlisten_all(self) -> None:
            for bus, event, handler in self._subscriptions:
                bus.unsubscribe(event, handler)
            self._subscriptions.clear()
