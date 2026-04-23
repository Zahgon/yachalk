from typing import Union

from .types import ColorMode, Code
from .ansi import (
    Mod,
    Color,
    BgColor,
    Ansi16Code,
    wrap_ansi_16,
)
from .utils import get_code_from_rgb, hex_to_rgb
from .chalk_builder import ChalkBuilder


class ChalkFactory:
    def __init__(self, mode: ColorMode = ColorMode.FullTrueColor):
        self._mode = mode

    # Internal helpers

    def _create_generator_from_ansi_16_code(self, ansi_16_code: Ansi16Code) -> "ChalkBuilder":
        pass

    # Color mode control

    def get_color_mode(self) -> ColorMode:
        pass

    def set_color_mode(self, mode: ColorMode) -> None:
        pass

    def disable_all_ansi(self) -> None:
        pass

    def enable_basic_colors(self) -> None:
        pass

    def enable_extended_colors(self) -> None:
        pass

    def enable_full_colors(self) -> None:
        pass

    # General style function

    def style(self, code: Union[Code, Ansi16Code]) -> ChalkBuilder:
        pass

    # Modifiers

    @property
    def reset(self) -> ChalkBuilder:
        pass

    @property
    def bold(self) -> ChalkBuilder:
        pass

    @property
    def dim(self) -> ChalkBuilder:
        pass

    @property
    def italic(self) -> ChalkBuilder:
        pass

    @property
    def underline(self) -> ChalkBuilder:
        pass

    @property
    def overline(self) -> ChalkBuilder:
        pass

    @property
    def inverse(self) -> ChalkBuilder:
        pass

    @property
    def hidden(self) -> ChalkBuilder:
        pass

    @property
    def strikethrough(self) -> ChalkBuilder:
        pass

    @property
    def visible(self) -> "ChalkBuilder":
        pass

    # Foreground colors

    @property
    def black(self) -> ChalkBuilder:
        pass

    @property
    def red(self) -> ChalkBuilder:
        pass

    @property
    def green(self) -> ChalkBuilder:
        pass

    @property
    def yellow(self) -> ChalkBuilder:
        pass

    @property
    def blue(self) -> ChalkBuilder:
        pass

    @property
    def magenta(self) -> ChalkBuilder:
        pass

    @property
    def cyan(self) -> ChalkBuilder:
        pass

    @property
    def white(self) -> ChalkBuilder:
        pass

    @property
    def black_bright(self) -> ChalkBuilder:
        pass

    @property
    def red_bright(self) -> ChalkBuilder:
        pass

    @property
    def green_bright(self) -> ChalkBuilder:
        pass

    @property
    def yellow_bright(self) -> ChalkBuilder:
        pass

    @property
    def blue_bright(self) -> ChalkBuilder:
        pass

    @property
    def magenta_bright(self) -> ChalkBuilder:
        pass

    @property
    def cyan_bright(self) -> ChalkBuilder:
        pass

    @property
    def white_bright(self) -> ChalkBuilder:
        pass

    @property
    def gray(self) -> ChalkBuilder:
        pass

    @property
    def grey(self) -> ChalkBuilder:
        pass

    # Background colors

    @property
    def bg_black(self) -> ChalkBuilder:
        pass

    @property
    def bg_red(self) -> ChalkBuilder:
        pass

    @property
    def bg_green(self) -> ChalkBuilder:
        pass

    @property
    def bg_yellow(self) -> ChalkBuilder:
        pass

    @property
    def bg_blue(self) -> ChalkBuilder:
        pass

    @property
    def bg_magenta(self) -> ChalkBuilder:
        pass

    @property
    def bg_cyan(self) -> ChalkBuilder:
        pass

    @property
    def bg_white(self) -> ChalkBuilder:
        pass

    @property
    def bg_black_bright(self) -> ChalkBuilder:
        pass

    @property
    def bg_red_bright(self) -> ChalkBuilder:
        pass

    @property
    def bg_green_bright(self) -> ChalkBuilder:
        pass

    @property
    def bg_yellow_bright(self) -> ChalkBuilder:
        pass

    @property
    def bg_blue_bright(self) -> ChalkBuilder:
        pass

    @property
    def bg_magenta_bright(self) -> ChalkBuilder:
        pass

    @property
    def bg_cyan_bright(self) -> ChalkBuilder:
        pass

    @property
    def bg_white_bright(self) -> ChalkBuilder:
        pass

    @property
    def bg_gray(self) -> ChalkBuilder:
        pass

    @property
    def bg_grey(self) -> ChalkBuilder:
        pass

    # rgb/hex

    def rgb(self, r: int, g: int, b: int) -> ChalkBuilder:
        pass

    def hex(self, hex: str) -> ChalkBuilder:
        pass

    def bg_rgb(self, r: int, g: int, b: int) -> ChalkBuilder:
        pass

    def bg_hex(self, hex: str) -> ChalkBuilder:
        pass
