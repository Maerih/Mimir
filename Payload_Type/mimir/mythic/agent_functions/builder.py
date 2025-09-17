from mythic_container.PayloadBuilder import *
from mythic_container.MythicCommandBase import *


class BasicCommandAugment(PayloadType):
    name = "mimir"
    author = "@Maerih"
    supported_os = [SupportedOS.MacOS, SupportedOS.Windows]
    description = """Mimir is a cross-platform agent designed for macOS and Windows environments. Inspired by the Norse figure Mímir, the keeper of wisdom and hidden knowledge, this agent emphasizes intelligence gathering, stealth, and persistence while remaining lightweight."""
    agent_path = pathlib.Path(".") / "basic_command_augment"
    agent_icon_path = agent_path / "agent_functions" / "basic_command_augment.svg"
    agent_code_path = agent_path / "agent_code"
    command_augment_supported_agents = [] # this means these commands are injected into all agent's callbacks on macOS
    agent_type = AgentType.CommandAugment
