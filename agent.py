"""ASI:One Chat Protocol adapter. Set STEPWISE_SEED outside source control."""
from datetime import datetime, timezone
import os
from uagents import Agent, Context, Protocol
from uagents_core.contrib.protocols.chat import (
    ChatAcknowledgement, ChatMessage, TextContent, chat_protocol_spec,
)
from lesson import reply

agent = Agent(name="stepwise-tutor", seed=os.environ["STEPWISE_SEED"], mailbox=True)
chat = Protocol(spec=chat_protocol_spec)

@chat.on_message(ChatMessage)
async def handle_message(ctx: Context, sender: str, msg: ChatMessage):
    await ctx.send(sender, ChatAcknowledgement(
        timestamp=datetime.now(timezone.utc), acknowledged_msg_id=msg.msg_id))
    text = " ".join(item.text for item in msg.content if isinstance(item, TextContent))
    await ctx.send(sender, ChatMessage(content=[TextContent(type="text", text=reply(text))]))

@chat.on_message(ChatAcknowledgement)
async def handle_ack(ctx: Context, sender: str, msg: ChatAcknowledgement):
    pass

agent.include(chat, publish_manifest=True)

if __name__ == "__main__":
    agent.run()
