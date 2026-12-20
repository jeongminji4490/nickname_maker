import reflex as rx

from nickname_maker.styles import (
    PANEL_BG,
    BORDER_DARK,
    TEXT_PRIMARY,
    TEXT_MUTED,
)

def _retro_frame(child: rx.Component) -> rx.Component:
    return rx.box(
        child,
        width="100%",
        bg=PANEL_BG,
        border=f"2px solid {BORDER_DARK}",
        border_radius="0px",
        box_shadow="inset 2px 2px 0px #888888, inset -2px -2px 0px #FFFFFF",
    )


def retro_input(
    placeholder: str,
    value: rx.Var,
    on_change,
    input_type: str = "text",
) -> rx.Component:
    return _retro_frame(
        rx.input(
            type=input_type,
            placeholder=placeholder,
            value=value,
            on_change=on_change,
            width="100%",
            bg="transparent",
            border="none",
            border_radius="0px",
            color=TEXT_PRIMARY,
            style={"color": TEXT_PRIMARY, "color_scheme": "light"},
            _placeholder={
                "color": TEXT_MUTED,
                "opacity": "1",
            },
        )
    )
    
def retro_select(
    options: list[str],
    placeholder: str,
    value: rx.Var,
    on_change,
) -> rx.Component:
    return _retro_frame(
        rx.select(
            options,
            placeholder=placeholder,
            value=value,
            on_change=on_change,
            width="100%",
            bg="transparent",
            border="none",
            border_radius="0px",
            color=TEXT_PRIMARY,
        )
    )