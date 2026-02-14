from typing import Dict, Any
from app.infrastructure.discord.client import bot
from app.core.config import settings
from app.domain.automation.message_builder import GitHubMessageBuilder
from app.application.dtos.github import PushPayload, PullRequestPayload

class NotifierService:
    @staticmethod
    async def process_github_event(event_type: str, raw_payload: Dict[str, Any]):
        embed = None
        target_channel_id = None

        try:
            if event_type == "push":
                dto = PushPayload(**raw_payload)

                clean_data = dto.model_dump()

                embed = GitHubMessageBuilder.build_push_event(clean_data)
                target_channel_id = settings.CH_GITHUB_LOGS

            elif event_type == "pull_request":
                dto = PullRequestPayload(**raw_payload)
                clean_data = dto.model_dump()

                embed = GitHubMessageBuilder.build_pr_event(clean_data)
                target_channel_id = settings.CH_GITHUB_LOGS

        except Exception as e:
            print(f"❌ Error processing GitHub event: {e}")
            return {"status": "error", "detail": str(e)}

        if embed and target_channel_id:
            channel = bot.get_channel(target_channel_id)
            if channel:
                await channel.send(embed=embed)
                return {"status": "sent", "channel": target_channel_id}
            else:
                print(f"⚠️ Channel {target_channel_id} not found.")
                return {"status": "failed", "detail": "Channel not found"}

        return {"status": "ignored", "detail": "Event type not handled"}
