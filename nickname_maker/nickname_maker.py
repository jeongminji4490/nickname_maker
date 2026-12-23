import reflex as rx
from . import styles, schemas
from .states import State
from .components.form_fields import retro_select, retro_input
from .components.cards import metric_card, nickname_card

GENDER_OPTIONS = ["", "Male", "Female", "Prefer not to say"]
MBTI_OPTIONS = [
    "",
    "INTJ", "INTP", "ENTJ", "ENTP",
    "INFJ", "INFP", "ENFJ", "ENFP",
    "ISTJ", "ISFJ", "ESTJ", "ESFJ",
    "ISTP", "ISFP", "ESTP", "ESFP",
]
PURPOSE_OPTIONS = [
    "",
    "Work / Slack",
    "GitHub / Dev",
    "Social Media",
    "Community / Forum",
    "Gaming",
    "General",
]

def category_section(category: schemas.NicknameCategory) -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.text(
                f"[{category['theme']}]",
                size="3",
                weight="bold",
                color=styles.TEXT_PRIMARY,
                font_family=styles.MONO_FONT,
            ),
            rx.grid(
                rx.foreach(category["nicknames"], nickname_card),
                columns=rx.breakpoints(initial="1", md="3"),
                spacing="3",
                width="100%",
            ),
            spacing="3",
            width="100%",
        ),
        padding="14px",
        bg=styles.PANEL_BG,
        border=f"2px solid {styles.BORDER_DARK}",
        box_shadow=f"4px 4px 0px {styles.BORDER_DARK}",
        width="100%",
    )


def index() -> rx.Component:
    return rx.box(
        rx.container(
            rx.vstack(
                rx.box(
                    # Title Bar
                    rx.hstack(
                        rx.text(
                            "⚡ Developed by Minji Jeong",
                            font_family=styles.MONO_FONT,
                            weight="bold",
                            color=styles.CARD_BG,
                            size="3",
                        ),
                        rx.hstack(
                            rx.box("_", border="1.5px solid #FFFFFF", px="6px", py="2px", color=styles.CARD_BG),
                            rx.box("□", border="1.5px solid #FFFFFF", px="6px", py="2px", color=styles.CARD_BG),
                            rx.box("✕", border="1.5px solid #FFFFFF", px="6px", py="2px", color=styles.CARD_BG),
                            spacing="1",
                        ),
                        bg=styles.TITLE_BAR_TEAL,
                        width="100%",
                        padding="8px 12px",
                        justify_content="space-between",
                        border_bottom=f"2.5px solid {styles.BORDER_DARK}",
                    ),
                    # Body
                    rx.vstack(
                        rx.vstack(
                            rx.box(
                                rx.image(
                                    src="title.png",
                                    max_width="520px",
                                    width="100%",
                                    height="auto",
                                    style={"imageRendering": "pixelated"},
                                ),
                                display="flex",
                                justify_content="center",
                                width="100%",
                            ),
                            # rx.text(
                            #     "Create your own unique nickname!",
                            #     font_family=styles.MONO_FONT,
                            #     color=styles.TEXT_SECONDARY,
                            #     size="2",
                            # ),
                            align_items="center",
                            padding_y="3",
                            width="100%",
                            border_bottom=f"1px dashed {styles.BORDER_DARK}",
                        ),
                        rx.hstack(
                            rx.text("💾 Enter your information", font_family=styles.MONO_FONT, weight="bold", size="3", color=styles.TEXT_PRIMARY),
                            rx.badge("VERSION - 2.0", bg=styles.ACCENT_YELLOW, color=styles.TEXT_PRIMARY, border=f"1.5px solid {styles.BORDER_DARK}", border_radius="0px"),
                            width="100%",
                            justify_content="space-between",
                            align="center",
                        ),
                        rx.grid(
                            rx.vstack(
                                rx.text("Name *", font_family=styles.MONO_FONT, size="2", weight="bold", color=styles.TEXT_PRIMARY),
                                retro_input("John Doe", State.name, State.set_name),
                                rx.text("Desired Vibe *", font_family=styles.MONO_FONT, size="2", weight="bold", color=styles.TEXT_PRIMARY),
                                retro_input("e.g., cute, cool, funny", State.vibe, State.set_vibe),
                                rx.text("Age (Optional)", font_family=styles.MONO_FONT, size="2", weight="bold", color=styles.TEXT_PRIMARY),
                                retro_input("e.g., 25", State.age_input, State.set_age_input, input_type="number"),
                                rx.text("MBTI (Optional)", font_family=styles.MONO_FONT, size="2", weight="bold", color=styles.TEXT_PRIMARY),
                                retro_select(MBTI_OPTIONS, "Select MBTI", State.mbti, State.set_mbti),
                                spacing="2",
                                width="100%",
                            ),
                            rx.vstack(
                                rx.text("Gender (Optional)", font_family=styles.MONO_FONT, size="2", weight="bold", color=styles.TEXT_PRIMARY),
                                retro_select(GENDER_OPTIONS, "Select gender", State.gender, State.set_gender),
                                rx.text("Purpose (Optional)", font_family=styles.MONO_FONT, size="2", weight="bold", color=styles.TEXT_PRIMARY),
                                retro_select(PURPOSE_OPTIONS, "Where will you use it?", State.purpose, State.set_purpose),
                                rx.text("Interests (Optional, comma-separated)", font_family=styles.MONO_FONT, size="2", weight="bold", color=styles.TEXT_PRIMARY),
                                retro_input("e.g., coding, coffee, cats, space", State.interests_input, State.set_interests_input),
                                spacing="2",
                                width="100%",
                            ),
                            columns=rx.breakpoints(initial="1", md="2"),
                            spacing="4",
                            width="100%",
                        ),
                        rx.button(
                            rx.cond(
                                State.is_loading,
                                rx.hstack(rx.spinner(size="2"), rx.text("GENERATING...")),
                                rx.text("⚡ GENERATE NICKNAME! ⚡"),
                            ),
                            on_click=State.submit_form,
                            disabled=State.is_loading,
                            width="100%",
                            bg=styles.BUTTON_GREEN,
                            color=styles.CARD_BG,
                            border=f"3px solid {styles.BORDER_DARK}",
                            border_radius="0px",
                            box_shadow=f"4px 4px 0px {styles.BORDER_DARK}",
                            font_family=styles.MONO_FONT,
                            font_weight="bold",
                            size="3",
                            _hover={"transform": "translate(1px, 1px)", "box_shadow": f"3px 3px 0px {styles.BORDER_DARK}"},
                            _active={"transform": "translate(3px, 3px)", "box_shadow": f"1px 1px 0px {styles.BORDER_DARK}"},
                            margin_top="2",
                        ),
                        # Alerts
                        rx.cond(
                            State.error_message != "",
                            rx.callout(State.error_message, color_scheme="red", variant="soft", width="100%"),
                        ),
                        rx.cond(
                            State.info_message != "",
                            rx.callout(State.info_message, color_scheme="blue", variant="soft", width="100%"),
                        ),
                        rx.cond(
                            State.success_message != "",
                            rx.callout(State.success_message, color_scheme="green", variant="soft", width="100%"),
                        ),
                        # Results
                        rx.cond(
                            State.has_result,
                            rx.vstack(
                                rx.divider(border_color=styles.BORDER_DARK),
                                rx.text("📝 Input Information", font_family=styles.MONO_FONT, weight="bold", size="4", color=styles.TEXT_PRIMARY),
                                rx.grid(
                                    metric_card("Name", State.result_input["name"]),
                                    metric_card("Vibe", State.result_input["vibe"]),
                                    metric_card("Age", State.result_input["age"].to(str)),
                                    metric_card("Gender", State.result_input["gender"]),
                                    metric_card("MBTI", State.result_input["mbti"]),
                                    metric_card("Purpose", State.result_input["purpose"]),
                                    columns=rx.breakpoints(initial="2", md="3"),
                                    spacing="3",
                                    width="100%",
                                ),
                                rx.hstack(
                                    rx.text("Interests:", font_family=styles.MONO_FONT, size="2", weight="bold", color=styles.TEXT_PRIMARY),
                                    rx.foreach(
                                        State.result_input["interests"],
                                        lambda tag: rx.badge(
                                            tag,
                                            bg=styles.ACCENT_YELLOW,
                                            color=styles.TEXT_PRIMARY,
                                            border=f"1.5px solid {styles.BORDER_DARK}",
                                            border_radius="0px",
                                        ),
                                    ),
                                    wrap="wrap",
                                    spacing="2",
                                    align="center",
                                ),
                                rx.text("🎯 Recommended Nicknames", font_family=styles.MONO_FONT, weight="bold", size="4", color=styles.TEXT_PRIMARY),
                                rx.vstack(
                                    rx.foreach(State.categories, category_section),
                                    spacing="3",
                                    width="100%",
                                ),
                                spacing="3",
                                width="100%",
                            ),
                        ),
                        spacing="3",
                        padding="16px",
                        width="100%",
                    ),
                    bg=styles.WINDOW_BG,
                    border=f"3px solid {styles.BORDER_DARK}",
                    box_shadow=f"6px 6px 0px {styles.BORDER_DARK}",
                    width="100%",
                ),
                padding_y="6",
                width="100%",
            ),
            max_width="850px",
        ),
        bg=styles.BG_COLOR,
        display="flex",
        justify_content="center",
        align_items="center",
        min_height="100vh",
        width="100%",
        # background_image="radial-gradient(#99A690 1.5px, transparent 1.5px)",
        background_image="url('/background.png')",
        background_size="cover",
        background_position="center",
        background_repeat="no-repeat",
        background_attachment="fixed",
        show_built_with_reflex=False,
    )

app = rx.App(
    theme=rx.theme(
        appearance="light",
        radius="medium",
    ),
    stylesheets=["style.css"],
)
app.add_page(index, title="Nickname Maker")