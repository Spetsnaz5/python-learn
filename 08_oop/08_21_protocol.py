"""
typing.Protocol：結構化型別（structural typing）對照 ABC

- ABC：名義型別（nominal typing），必須「明確繼承」才算實作該介面。
- Protocol：結構化型別，只要方法簽名符合就相容，不需要繼承。
- @runtime_checkable 的 Protocol 才能配合 isinstance()，且只檢查方法是否存在。
PHP 對照：ABC ≈ interface + implements；Protocol 較接近 TypeScript 的結構型別，PHP 無直接對應。
"""

from abc import ABC, abstractmethod
from typing import Protocol, runtime_checkable


# ---- ABC 版本：必須 class X(SpeakerABC) ----
class SpeakerABC(ABC):
    @abstractmethod
    def speak(self) -> str:
        ...


class Dog(SpeakerABC):
    def speak(self) -> str:
        return "汪"


# ---- Protocol 版本：不需要繼承 ----
class SpeakerProto(Protocol):
    def speak(self) -> str:
        ...


class Cat:                            # 沒有繼承任何類別，方法符合即可
    def speak(self) -> str:
        return "喵"


class Robot:
    def speak(self) -> str:
        return "嗶嗶"


def announce(s: SpeakerProto) -> None:
    print(s.speak())


announce(Cat())                       # 喵
announce(Robot())                     # 嗶嗶
announce(Dog())                       # 汪（Dog 也符合結構）


# ---- runtime_checkable：isinstance 只檢查方法是否存在 ----
@runtime_checkable
class Closable(Protocol):
    def close(self) -> None:
        ...


class FileLike:
    def close(self) -> None:
        print("關閉 FileLike")


print(isinstance(FileLike(), Closable))   # True（有 close 方法即可）
print(isinstance(Cat(), Closable))        # False

# ABC 要求明確繼承，isinstance 結果不同
print(isinstance(Dog(), SpeakerABC))      # True
print(isinstance(Cat(), SpeakerABC))      # False  ← 沒繼承 ABC 就不算

# 沒加 @runtime_checkable 的 Protocol 不能用 isinstance
try:
    isinstance(Cat(), SpeakerProto)
except TypeError as e:
    print("Protocol 未 runtime_checkable:", e)
