#!/usr/bin/env python3
import click
import requests
import webbrowser
import time
import threading
import datetime

# ── CONFIG ──────────────────────────────────────────────
CITY = "Kathmandu"
WEATHER_API = f"https://wttr.in/{CITY}?format=3"

SITES = {
    "youtube": "https://youtube.com",
    "google": "https://google.com",
    "github": "https://github.com",
    "spotify": "https://open.spotify.com",
    "reddit": "https://reddit.com",
}

APPS = {
    "spotify": "spotify",
    "vscode": "code",
    "terminal": "alacritty",
    "music": "kew",
}


# ── CLI GROUP ────────────────────────────────────────────
@click.group()
def cli():
    """🎩 Buttler — your personal CLI assistant"""
    pass


# ── TIMER ───────────────────────────────────────────────
@cli.command()
@click.argument("duration")
@click.option("--message", "-m", default="Time is up!", help="Custom message")
def timer(duration, message):
    """Set a timer. e.g: buttler timer 25m"""
    unit = duration[-1]
    value = int(duration[:-1])
    if unit == "s":
        seconds = value
    elif unit == "m":
        seconds = value * 60
    elif unit == "h":
        seconds = value * 3600
    else:
        click.echo("Use s, m or h. e.g: 25m")
        return
    click.echo(f"⏱  Timer set for {duration}")
    time.sleep(seconds)
    click.echo(f"\n {message}")


# ── REMINDER ─────────────────────────────────────────────
@cli.command()
@click.argument("duration")
@click.argument("message")
def remind(duration, message):
    """Set a reminder. e.g: buttler remind 10m 'call mum'"""
    unit = duration[-1]
    value = int(duration[:-1])
    if unit == "s":
        seconds = value
    elif unit == "m":
        seconds = value * 60
    elif unit == "h":
        seconds = value * 3600
    else:
        click.echo("Use s, m or h. e.g: 10m")
        return

    def _remind():
        time.sleep(seconds)
        click.echo(f"\n Reminder: {message}")

    t = threading.Thread(target=_remind)
    t.daemon = True
    t.start()
    click.echo(f" Reminder set: '{message}' in {duration}")


# ── OPEN ─────────────────────────────────────────────────
@cli.command()
@click.argument("name")
def open(name):
    """Open a website or app. e.g: buttler open youtube"""
    name = name.lower()
    if name in SITES:
        click.echo(f" Opening {name}...")
        webbrowser.open(SITES[name])
    elif name in APPS:
        click.echo(f" Opening {name}...")
        import subprocess

        subprocess.Popen([APPS[name]])
    else:
        click.echo(f" Unknown: {name}")
        click.echo(f"Known sites: {', '.join(SITES.keys())}")
        click.echo(f"Known apps: {', '.join(APPS.keys())}")


# ── WEATHER ──────────────────────────────────────────────
@cli.command()
@click.option("--city", "-c", default=CITY, help="City name")
def weather(city):
    """Get current weather. e.g: buttler weather"""
    try:
        response = requests.get(f"https://wttr.in/{city}?format=3", timeout=5)
        click.echo(f"🌤  {response.text.strip()}")
    except requests.RequestException:
        click.echo("Could not fetch weather. Check internet.")


# ── JOKE ─────────────────────────────────────────────────
@cli.command()
def joke():
    """Get a random joke"""
    try:
        r = requests.get("https://official-joke-api.appspot.com/random_joke", timeout=5)
        data = r.json()
        click.echo(f"{data['setup']}")
        input("   Press Enter for punchline...")
        click.echo(f"   {data['punchline']}")
    except requests.RequestException:
        click.echo("❌ Could not fetch joke. Check internet.")


# ── QUOTE ────────────────────────────────────────────────
@cli.command()
def quote():
    """Get a motivational quote"""
    try:
        r = requests.get("https://zenquotes.io/api/random", timeout=5)
        data = r.json()[0]
        click.echo(f"\n💭 \"{data['q']}\"")
        click.echo(f"   — {data['a']}\n")
    except requests.RequestException:
        click.echo(" Could not fetch quote. Check internet.")


if __name__ == "__main__":
    cli()
