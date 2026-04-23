import re

from typing import List, Union

from .types import ColorMode, Code
from .ansi import (
    Mod,
    Color,
    BgColor,
    Ansi16Code,
    wrap_ansi_16,
)
from .utils import get_code_from_rgb, hex_to_rgb


class ChalkBuilder:
    def __init__(self, mode: ColorMode, codes: List[Code]):
        self._mode = mode
        self._codes = codes
        self._only_visible_if_supported = False

    def __call__(self, *args: object, sep: str = " ") -> str:
        if self._only_visible_if_supported and self._mode == ColorMode.AllOff:
            return ""

        if len(args) == 1 and isinstance(args[0], str):
            s = args[0]
        else:
            s = sep.join([str(arg) for arg in args])

        all_on = "".join([code.on for code in self._codes])
        all_off = "".join([code.off for code in self._codes])

        if "\u001b" in s:
            for code in self._codes:
                # Note: It seems to be necessary to replace the off code not just by
                # the on code, but keep the off code as well due to issues discussed here:
                # https://github.com/chalk/chalk/pull/335
                # https://github.com/chalk/chalk/issues/334
                # https://github.com/doowb/ansi-colors#nested-styling-bug
                s = s.replace(code.off, code.off + code.on)

        # Handle nested resets
        s = re.sub(
            "(\x1b\\[0m.*?\x1b\\[0m)",
            all_off + "\\1" + all_on,
            s,
        )

        # Handle newlines by closing and re-opening all styles
        if "\n" in s:
            s = re.sub(
                r"(\r?\n)",
                all_off + r"\1" + all_on,
                s,
            )

        return all_on + s + all_off

    # General style function

    def style(self, code: Union[Code, Ansi16Code]) -> "ChalkBuilder":
        pass

    # Modifiers

    @property
    def reset(self) -> "ChalkBuilder":
        pass

    @property
    def bold(self) -> "ChalkBuilder":
        pass

    @property
    def dim(self) -> "ChalkBuilder":
        pass

    @property
    def italic(self) -> "ChalkBuilder":
        pass

    @property
    def underline(self) -> "ChalkBuilder":
        pass

    @property
    def overline(self) -> "ChalkBuilder":
        pass

    @property
    def inverse(self) -> "ChalkBuilder":
        pass

    @property
    def hidden(self) -> "ChalkBuilder":
        pass

    @property
    def strikethrough(self) -> "ChalkBuilder":
        pass

    @property
    def visible(self) -> "ChalkBuilder":
        pass

    # Foreground colors

    @property
    def black(self) -> "ChalkBuilder":
        pass

    @property
    def red(self) -> "ChalkBuilder":
        pass

    @property
    def green(self) -> "ChalkBuilder":
        pass

    @property
    def yellow(self) -> "ChalkBuilder":
        pass

    @property
    def blue(self) -> "ChalkBuilder":
        pass

    @property
    def magenta(self) -> "ChalkBuilder":
        pass

    @property
    def cyan(self) -> "ChalkBuilder":
        pass

    @property
    def white(self) -> "ChalkBuilder":
        pass

    @property
    def black_bright(self) -> "ChalkBuilder":
        pass

    @property
    def red_bright(self) -> "ChalkBuilder":
        pass

    @property
    def green_bright(self) -> "ChalkBuilder":
        pass

    @property
    def yellow_bright(self) -> "ChalkBuilder":
        pass

    @property
    def blue_bright(self) -> "ChalkBuilder":
        pass

    @property
    def magenta_bright(self) -> "ChalkBuilder":
        pass

    @property
    def cyan_bright(self) -> "ChalkBuilder":
        pass

    @property
    def white_bright(self) -> "ChalkBuilder":
        pass

    @property
    def gray(self) -> "ChalkBuilder":
        pass

    @property
    def grey(self) -> "ChalkBuilder":
        pass

    # Background colors

    @property
    def bg_black(self) -> "ChalkBuilder":
        pass

    @property
    def bg_red(self) -> "ChalkBuilder":
        pass

    @property
    def bg_green(self) -> "ChalkBuilder":
        pass

    @property
    def bg_yellow(self) -> "ChalkBuilder":
        pass

    @property
    def bg_blue(self) -> "ChalkBuilder":
        pass

    @property
    def bg_magenta(self) -> "ChalkBuilder":
        pass

    @property
    def bg_cyan(self) -> "ChalkBuilder":
        pass

    @property
    def bg_white(self) -> "ChalkBuilder":
        pass

    @property
    def bg_black_bright(self) -> "ChalkBuilder":
        pass

    @property
    def bg_red_bright(self) -> "ChalkBuilder":
        pass

    @property
    def bg_green_bright(self) -> "ChalkBuilder":
        pass

    @property
    def bg_yellow_bright(self) -> "ChalkBuilder":
        pass

    @property
    def bg_blue_bright(self) -> "ChalkBuilder":
        pass

    @property
    def bg_magenta_bright(self) -> "ChalkBuilder":
        pass

    @property
    def bg_cyan_bright(self) -> "ChalkBuilder":
        pass

    @property
    def bg_white_bright(self) -> "ChalkBuilder":
        pass

    @property
    def bg_gray(self) -> "ChalkBuilder":
        pass

    @property
    def bg_grey(self) -> "ChalkBuilder":
        pass

    # rgb/hex

    def rgb(self, r: int, g: int, b: int) -> "ChalkBuilder":
        pass

    def hex(self, hex: str) -> "ChalkBuilder":
        pass

    def bg_rgb(self, r: int, g: int, b: int) -> "ChalkBuilder":
        pass

    def bg_hex(self, hex: str) -> "ChalkBuilder":
        pass
