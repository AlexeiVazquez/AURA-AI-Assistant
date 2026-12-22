import webbrowser


WEBSITES = {
    "google": "https://www.google.com",
    "youtube": "https://www.youtube.com",
    "github": "https://github.com",
    "chatgpt": "https://chatgpt.com",
    "claude": "https://claude.ai",
    "spotify web": "https://open.spotify.com",
    "coursera": "https://www.coursera.org",
    "twitch": "https://www.twitch.tv",
}


def open_website(site_name: str) -> str:
    site_name = site_name.lower().strip()

    if site_name not in WEBSITES:
        return f"Todavía no tengo registrada la página {site_name}."

    try:
        if webbrowser.open(WEBSITES[site_name]):
            return f"Claro, abriendo {site_name}."

        return f"No pude abrir {site_name}."

    except Exception:
        return f"Ocurrió un problema al abrir {site_name}."
