import discord
from datetime import datetime
from typing import Dict, Any

class GitHubMessageBuilder:
    """
    Domain Service untuk mengubah Raw Payload GitHub menjadi Discord Embed yang rapi.
    """

    @staticmethod
    def build_push_event(payload: Dict[str, Any]) -> discord.Embed:
        ref = payload.get("ref", "unknown branch")
        branch = ref.split("/")[-1]
        repo_name = payload.get("repository", {}).get("full_name", "Unknown Repo")
        pusher = payload.get("pusher", {}).get("name", "Ghost")
        commits = payload.get("commits", [])
        compare_url = payload.get("compare", "")

        # Buat Embed Base
        embed = discord.Embed(
            title=f"🚀 New Push to `{branch}`",
            description=f"**{repo_name}** has new updates.",
            color=0x171515,  # GitHub Dark Mode Color
            timestamp=datetime.now()
        )
        embed.set_author(name=pusher, icon_url="https://github.githubassets.com/images/modules/logos_page/GitHub-Mark.png")

        # List Commit (Maksimal 5 agar tidak spam)
        commit_list = ""
        for commit in commits[:5]:
            msg = commit.get("message", "").split("\n")[0]  # Ambil baris pertama saja
            url = commit.get("url", "")
            commit_id = commit.get("id", "")[:7]  # Short hash
            commit_list += f"[`{commit_id}`] {msg} - \n"

        if len(commits) > 5:
            commit_list += f"... and {len(commits) - 5} more commits."

        embed.add_field(name=f"Commits ({len(commits)})", value=commit_list or "No commit message", inline=False)
        embed.add_field(name="Compare Changes", value=f"[View Diff]({compare_url})", inline=False)

        return embed

    @staticmethod
    def build_pr_event(payload: Dict[str, Any]) -> discord.Embed:
        action = payload.get("action")
        pr = payload.get("pull_request", {})
        repo_name = payload.get("repository", {}).get("full_name", "")

        title = pr.get("title", "")
        url = pr.get("html_url", "")
        user = pr.get("user", {}).get("login", "")
        avatar = pr.get("user", {}).get("avatar_url", "")
        merged = pr.get("merged", False)

        # Logic Penentuan Warna & Status
        if action == "opened":
            status_text = "🟢 PR Opened"
            color = 0x2ecc71 # Green
        elif action == "closed" and merged:
            status_text = "🟣 PR Merged"
            color = 0x8e44ad # Purple
        elif action == "closed" and not merged:
            status_text = "🔴 PR Closed/Rejected"
            color = 0xe74c3c # Red
        else:
            status_text = f"PR {action.capitalize()}"
            color = 0x95a5a6 # Grey

        embed = discord.Embed(
            title=f"{status_text}: #{pr.get('number')} {title}",
            url=url,
            description=f"Repository: **{repo_name}**",
            color=color,
            timestamp=datetime.now()
        )
        embed.set_thumbnail(url=avatar)
        embed.add_field(name="Author", value=user, inline=True)
        embed.add_field(name="State", value=pr.get("state").upper(), inline=True)

        body = pr.get("body", "")
        if body and len(body) > 100:
            body = body[:100] + "..."
        embed.add_field(name="Description", value=body or "No description provided.", inline=False)

        return embed
