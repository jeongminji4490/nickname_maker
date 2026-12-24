import os
import reflex as rx

is_prod = os.getenv("APP_ENV") == "prod"

config = rx.Config(
    app_name="nickname_maker",
    api_url="https://getuniquename.com" if is_prod else "http://localhost:8000",
    deploy_url="https://getuniquename.com" if is_prod else "http://localhost:3000",
    cors_allowed_origins= [
        "https://getuniquename.com",
    ] if is_prod else ["*"],
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
        rx.plugins.RadixThemesPlugin(),
    ],
)