import logging
import os
import re
from pathlib import Path

import discord
from discord import app_commands


IMAGE_ROOT = Path(__file__).resolve().parents[1] / "public" / "images"
BADGE_GUIDE = (
    "https://support.discord.com/hc/en-us/articles/44369363856663-"
    "Discord-Profile-Badges-What-Each-Badge-Means"
)
BADGE_DIRECTORY = (
    "https://support.discord.com/hc/en-us/articles/44393096706583-"
    "How-to-Manage-Your-Discord-Profile-Badges"
)
CLAIM_GUIDES = {
    "HypeSquad": (
        "Bravery, Brilliance, and Balance are legacy badges. Discord retired the House quiz. "
        "If you already earned a House badge, it stays on your account.",
    ),
    "Game Variety": (
        "Play different games that the Discord desktop app detects. Different experiences "
        "within the same game platform can count as one game.",
    ),
    "Game Time": (
        "Play games that the Discord desktop app detects. Discord adds your playtime "
        "across those games toward the same total.",
    ),
    "Streaming": (
        "Share your screen using the Discord desktop app while at least one other person "
        "is in the call.",
    ),
}
ACTIVITY_SETTINGS = (
    "Enable **Use data to personalize my Discord experience** under "
    "**User Settings → Data & Privacy**. Progress can take time to update."
)
POLICIES = {
    "Privacy Policy": (
        "The bot receives Discord interaction data, including account and server identifiers, "
        "command arguments, and menu selections, to process your request and deliver a reply. "
        "The bot does not store interaction history or badge progress. Standard runtime logs "
        "can include startup information and errors.\n\n"
        "Discord delivers interactions and replies under its own privacy policy. Contact the "
        "operator who installed the bot for questions about their hosting or logs. "
        "[Discord Privacy Policy](https://discord.com/privacy)"
    ),
    "Terms of Service": (
        "Badge Kit is an independent catalog and guide. Discord controls profile badge availability "
        "and awards. The bot's features and availability may change. By using it, you agree to "
        "follow Discord's Terms of Service and the rules of the server where it is installed. "
        "[Discord Terms of Service](https://discord.com/terms)"
    ),
    "Bot Rules": (
        "• Keep account tokens, passwords, and recovery codes private.\n"
        "• Follow Discord's rules and the server's rules.\n"
        "• Avoid spamming commands or attempting to bypass Discord's limits.\n"
        "• Report problems to the operator who installed the bot."
    ),
}
COLLECTIONS = {
    "badge": "Profile badges",
    "account_age": "Account age",
    "game_time": "Game time",
    "game_variety": "Game variety",
    "streaming": "Streaming",
    "gift": "Gifting",
    "nitro/v1": "Nitro V1",
    "nitro/v2": "Nitro V2",
    "void": "Void",
    "tag/original": "Server tags · Original",
    "tag/creepy-crawlies": "Server tags · Creepy Crawlies",
    "tag/flex": "Server tags · Flex",
    "tag/pet": "Server tags · Pet",
    "tag/plant": "Server tags · Plant",
    ".": "Other images and emojis",
}
IMAGE_NAMES = {
    "activedeveloper": "Active Developer",
    "automod": "AutoMod",
    "broze": "Bronze",
    "bughunter": "Bug Hunter",
    "bughuntertier2": "Bug Hunter (Tier 2)",
    "completedaquest": "Completed a Quest",
    "earlysupporter": "Early Supporter",
    "glod": "Gold",
    "hypesquad_balance": "HypeSquad Balance",
    "hypesquad_bravery": "HypeSquad Bravery",
    "hypesquad_brilliance": "HypeSquad Brilliance",
    "hypesquadevents": "HypeSquad Events",
    "lastmeadowonline": "Last Meadow Online",
    "orbsapprentice": "Orbs Apprentice",
    "originalyknownas": "Originally Known As",
    "partner": "Discord Partner",
    "staff": "Discord Staff",
    "supportscommands": "Supports Commands",
}


def image_name(path):
    if re.fullmatch(r"t[0-9]+", path.stem):
        return f"Tier {path.stem[1:]}"
    if re.fullmatch(r"age[0-9]+", path.stem):
        years = int(path.stem[3:])
        return f"{years} year" if years == 1 else f"{years} years"
    return IMAGE_NAMES.get(path.stem, path.stem.replace("-", " ").replace("_", " ").title())


def catalog():
    images = {}
    for collection in COLLECTIONS:
        paths = sorted((IMAGE_ROOT / collection).glob("*.png"), key=lambda path: (
            re.sub(r"\d+", lambda match: match[0].zfill(8), path.stem)
        ))
        images[collection] = {path.stem: path for path in paths}
    return images


class ArtworkPicker(discord.ui.View):
    def __init__(self, paths, placeholder, include_remove=False):
        super().__init__(timeout=300)
        self.paths = paths
        options = [
            discord.SelectOption(
                label=image_name(path).removeprefix("HypeSquad "),
                value=key,
            )
            for key, path in paths.items()
        ]
        if include_remove:
            options.append(discord.SelectOption(label="Remove from display", value="hide"))
        self.menu = discord.ui.Select(placeholder=placeholder, options=options)
        self.menu.callback = self.preview
        self.add_item(self.menu)

    async def preview(self, interaction):
        selection = interaction.data["values"][0]
        if selection == "hide":
            await interaction.response.send_message(
                "To hide a badge from your profile, open **Edit Profile**, select a badge, "
                f"and use the badge customization panel. [Discord's instructions]({BADGE_DIRECTORY})",
                ephemeral=True,
            )
            return
        await send_artwork(interaction, self.paths[selection])


async def send_artwork(interaction, path, collection=None):
    try:
        file = discord.File(path)
    except FileNotFoundError:
        await interaction.response.send_message("That image is unavailable.", ephemeral=True)
        return
    embed = discord.Embed(title=image_name(path), description=collection)
    embed.set_image(url=f"attachment://{file.filename}")
    try:
        await interaction.response.send_message(embed=embed, file=file, ephemeral=True)
    finally:
        file.close()


class BadgeBot(discord.Client):
    def __init__(self, guild_id):
        super().__init__(intents=discord.Intents.none(), allowed_mentions=discord.AllowedMentions.none())
        self.guild = discord.Object(id=guild_id) if guild_id else None
        self.tree = app_commands.CommandTree(self)
        self.images = catalog()
        if not any(self.images.values()):
            raise SystemExit(f"No badge artwork found in {IMAGE_ROOT}")

        badge = app_commands.Group(name="badge", description="Browse Discord Badge Kit artwork.")
        collections = [app_commands.Choice(name=name, value=key) for key, name in COLLECTIONS.items()]

        claim = app_commands.Group(
            name="claim", description="See how Discord awards profile badges.", parent=badge
        )

        async def claim_guide(interaction, name, collection):
            instructions = CLAIM_GUIDES[name]
            if collection == "badge":
                paths = {
                    key: self.images["badge"][key]
                    for key in ("hypesquad_bravery", "hypesquad_brilliance", "hypesquad_balance")
                    if key in self.images["badge"]
                }
                view = ArtworkPicker(paths, "Select a HypeSquad house", include_remove=True)
            else:
                instructions = f"{instructions}\n\n{ACTIVITY_SETTINGS}"
                paths = {
                    key: path for key, path in self.images[collection].items()
                    if re.fullmatch(r"t(?:[1-9]|10)", key)
                }
                view = ArtworkPicker(paths, "Select a tier to preview") if paths else None
            links = f"[Discord badge guide]({BADGE_GUIDE}) · [Badge Directory help]({BADGE_DIRECTORY})"
            embed = discord.Embed(title=name, description=f"{instructions}\n\n{links}")
            await interaction.response.send_message(embed=embed, view=view, ephemeral=True)

        @claim.command(name="hypesquad", description="Check HypeSquad availability and preview house badges.")
        async def hypesquad(interaction: discord.Interaction):
            await claim_guide(interaction, "HypeSquad", "badge")

        @claim.command(name="variety", description="See how to earn Game Variety and preview its tiers.")
        async def variety(interaction: discord.Interaction):
            await claim_guide(interaction, "Game Variety", "game_variety")

        @claim.command(name="time", description="See how to earn Game Time and preview its tiers.")
        async def time(interaction: discord.Interaction):
            await claim_guide(interaction, "Game Time", "game_time")

        @claim.command(name="streaming", description="See how to earn Streaming and preview its tiers.")
        async def streaming(interaction: discord.Interaction):
            await claim_guide(interaction, "Streaming", "streaming")

        @badge.command(name="policy", description="Read the bot's privacy policy, terms, or rules.")
        @app_commands.choices(document=[app_commands.Choice(name=name, value=name) for name in POLICIES])
        async def policy(interaction: discord.Interaction, document: app_commands.Choice[str]):
            embed = discord.Embed(title=document.name, description=POLICIES[document.value])
            await interaction.response.send_message(embed=embed, ephemeral=True)

        @badge.command(name="browse", description="List images in an artwork collection.")
        @app_commands.choices(collection=collections)
        async def browse(interaction: discord.Interaction, collection: app_commands.Choice[str]):
            paths = self.images[collection.value].values()
            names = "\n".join(f"• {image_name(path)}" for path in paths)
            embed = discord.Embed(title=collection.name, description=names or "No images available.")
            await interaction.response.send_message(embed=embed, ephemeral=True)

        @badge.command(name="show", description="Preview and download an image from the catalog.")
        @app_commands.choices(collection=collections)
        async def show(interaction: discord.Interaction, collection: app_commands.Choice[str], image: str):
            path = self.images[collection.value].get(image.strip().casefold())
            if path is None:
                await interaction.response.send_message(
                    "Choose an image from the autocomplete suggestions for that collection.", ephemeral=True
                )
                return
            await send_artwork(interaction, path, collection.name)

        @show.autocomplete("image")
        async def suggest_images(interaction: discord.Interaction, current: str):
            collection = getattr(interaction.namespace, "collection", None)
            query = current.strip().casefold()
            return [
                app_commands.Choice(name=image_name(path), value=key)
                for key, path in self.images.get(collection, {}).items()
                if query in key or query in image_name(path).casefold()
            ][:25]

        self.tree.add_command(badge, guild=self.guild)

    async def setup_hook(self):
        commands = await self.tree.sync(guild=self.guild)
        logging.getLogger(__name__).info("Synced %d command group(s)", len(commands))


def main():
    token = os.environ.get("BADGEKIT_BOT_TOKEN", "").strip()
    if not token:
        raise SystemExit("Set BADGEKIT_BOT_TOKEN to your Discord application bot token.")

    guild = os.environ.get("BADGEKIT_BOT_GUILD_ID", "").strip()
    if guild and (not re.fullmatch(r"[0-9]{1,20}", guild) or not 0 < int(guild) < 2**64):
        raise SystemExit("BADGEKIT_BOT_GUILD_ID must be a valid Discord server ID.")

    BadgeBot(int(guild) if guild else None).run(token)


if __name__ == "__main__":
    main()
