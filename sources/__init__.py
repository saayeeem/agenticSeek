"""
AgenticSeek Sources Package - AI-powered autonomous agents and tools.
"""

# Import main components
try:
    from .search_agent import SearchAgent
    SEARCH_AGENT_AVAILABLE = True
except ImportError:
    SEARCH_AGENT_AVAILABLE = False

# Try to import other agents
try:
    from .agents.agent import Agent
    from .agents.browser_agent import BrowserAgent
    from .agents.planner_agent import PlannerAgent
    AGENTS_AVAILABLE = True
except ImportError:
    AGENTS_AVAILABLE = False

# Try to import browser components
try:
    from .browser import WebBrowser
    BROWSER_AVAILABLE = True
except ImportError:
    BROWSER_AVAILABLE = False

# Export available components
__all__ = []

if SEARCH_AGENT_AVAILABLE:
    __all__.append('SearchAgent')

if AGENTS_AVAILABLE:
    __all__.extend(['Agent', 'BrowserAgent', 'PlannerAgent'])

if BROWSER_AVAILABLE:
    __all__.append('WebBrowser')

# Package metadata
__version__ = '1.0.0'
__author__ = 'AgenticSeek Team'
__description__ = 'AI-powered autonomous agents for web browsing and task execution'
