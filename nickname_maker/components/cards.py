import reflex as rx
from .. import styles
from ..schemas import NicknameItem

def metric_card(label: str, value: rx.Var) -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.text(label, size="1", color=styles.TEXT_SECONDARY, font_family=styles.MONO_FONT),
            rx.text(
                rx.cond(value, value, "-"),
                size="4",
                weight="bold",
                color=styles.TEXT_PRIMARY,
                font_family=styles.MONO_FONT,
            ),
            align_items="start",
            spacing="1",
        ),
        padding="10px 12px",
        bg=styles.PANEL_BG,
        border=f"2px solid {styles.BORDER_DARK}",
        box_shadow=f"3px 3px 0px {styles.BORDER_DARK}",
        width="100%",
    )


def nickname_card(item: NicknameItem) -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.text(item["name"], size="4", weight="bold", color=styles.TEXT_PRIMARY, font_family=styles.MONO_FONT),
            rx.text(item["description"], size="2", color=styles.TEXT_MUTED, font_family=styles.MONO_FONT),
            align_items="start",
            spacing="1",
        ),
        padding="12px",
        bg=styles.CARD_BG,
        border=f"2px solid {styles.BORDER_DARK}",
        box_shadow=f"3px 3px 0px {styles.BORDER_DARK}",
        width="100%",
    )

