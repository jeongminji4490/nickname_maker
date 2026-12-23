import reflex as rx

config = rx.Config(
    app_name="nickname_maker",
    api_url="https://getuniquename.com",
    deploy_url="https://getuniquename.com",
    cors_allowed_origins=[
        "https://getuniquename.com",
        "https://getuniquename.com",
        "http://localhost:3000",
    ],
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
        rx.plugins.RadixThemesPlugin(),
    ]
)