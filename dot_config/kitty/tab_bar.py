from kitty.fast_data_types import Screen
from kitty.tab_bar import DrawData, ExtraData, TabBarData, as_rgb, draw_title

LEFT_CAP = '\ue0b6'
RIGHT_CAP = '\ue0b4'
SOFT_SEPARATOR = '\ue0b5'


def draw_left_cap(screen: Screen, color: int, default_bg: int) -> None:
    # Colored glyph on the bar background, which stays translucent
    fg = screen.cursor.fg
    screen.cursor.fg = color
    screen.cursor.bg = default_bg
    screen.draw(LEFT_CAP)
    screen.cursor.fg = fg
    screen.cursor.bg = color


def draw_tab(
    draw_data: DrawData, screen: Screen, tab: TabBarData,
    before: int, max_tab_length: int, index: int, is_last: bool,
    extra_data: ExtraData
) -> int:
    tab_bg = screen.cursor.bg
    tab_fg = screen.cursor.fg
    default_bg = as_rgb(int(draw_data.default_bg))
    if extra_data.next_tab:
        next_tab_bg = as_rgb(draw_data.tab_bg(extra_data.next_tab))
        needs_soft_separator = next_tab_bg == tab_bg
    else:
        next_tab_bg = default_bg
        needs_soft_separator = False

    min_title_length = 1 + 2
    start_draw = 2

    if screen.cursor.x == 0:
        if tab_bg == default_bg:
            screen.draw(' ')
            start_draw = 1
        else:
            draw_left_cap(screen, tab_bg, default_bg)
            screen.draw(' ')
            start_draw = 2

    screen.cursor.bg = tab_bg
    if min_title_length >= max_tab_length:
        screen.draw('…')
    else:
        draw_title(draw_data, screen, tab, index, max_tab_length)
        extra = screen.cursor.x + start_draw - before - max_tab_length
        if extra > 0 and extra + 1 < screen.cursor.x:
            screen.cursor.x -= extra + 1
            screen.draw('…')

    if needs_soft_separator:
        prev_fg = screen.cursor.fg
        if tab_bg == tab_fg:
            screen.cursor.fg = default_bg
        elif tab_bg != default_bg:
            c1 = draw_data.inactive_bg.contrast(draw_data.default_bg)
            c2 = draw_data.inactive_bg.contrast(draw_data.inactive_fg)
            if c1 < c2:
                screen.cursor.fg = default_bg
        screen.draw(f' {SOFT_SEPARATOR}')
        screen.cursor.fg = prev_fg
    elif tab_bg == default_bg:
        screen.draw(' ')
        if extra_data.next_tab:
            draw_left_cap(screen, next_tab_bg, default_bg)
        else:
            screen.draw(' ')
    else:
        screen.draw(' ')
        screen.cursor.fg = tab_bg
        screen.cursor.bg = next_tab_bg
        screen.draw(RIGHT_CAP)

    end = screen.cursor.x
    if end < screen.columns:
        screen.draw(' ')
    return end
