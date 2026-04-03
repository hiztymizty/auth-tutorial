"""Terminal display utilities -- colors, boxes, banners for Auth Tutor."""

import os
import platform

# ANSI color codes
RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"
CYAN = "\033[96m"


def banner(title):
    """Big banner with double-line border and CYAN color for level titles."""
    width = 50
    border = "═" * width
    padded = title.center(width)
    return (
        f"{CYAN}{BOLD}"
        f"╔{border}╗\n"
        f"║{padded}║\n"
        f"╚{border}╝"
        f"{RESET}"
    )


def section_header(title):
    """Section header with single-line border and YELLOW color."""
    width = 50
    border = "─" * width
    return f"{YELLOW}{BOLD}┌{border}┐\n│ {title}\n└{border}┘{RESET}"


def success(message):
    """Green check-mark message."""
    return f"{GREEN}{BOLD}✓ {message}{RESET}"


def error(message):
    """Red cross message."""
    return f"{RED}{BOLD}✗ {message}{RESET}"


def info(message):
    """Blue info message."""
    return f"{BLUE}ℹ {message}{RESET}"


def warning(message):
    """Yellow warning message."""
    return f"{YELLOW}⚠ {message}{RESET}"


def story_text(text):
    """Magenta story-time message."""
    return f"{MAGENTA}{BOLD}📖 STORY TIME:{RESET} {MAGENTA}{text}{RESET}"


def code_block(code):
    """Bordered code display with CYAN color."""
    lines = code.split("\n")
    width = max(len(line) for line in lines) + 4
    border = "─" * width
    result = f"{CYAN}┌{border}┐\n"
    for line in lines:
        result += f"│  {line.ljust(width - 2)}│\n"
    result += f"└{border}┘{RESET}"
    return result


def code_output(output):
    """Green output display."""
    return f"{GREEN}{BOLD}▶ Output:{RESET} {GREEN}{output}{RESET}"


def wait_for_enter(prompt="Press Enter to continue..."):
    """Pause and wait for the user to press Enter."""
    input(f"{DIM}{prompt}{RESET}")


def clear_screen():
    """Clear the terminal screen."""
    if platform.system() == "Windows":
        os.system("cls")
    else:
        os.system("clear")


def menu_item(number, title, status="locked"):
    """Format a menu item with status icons.

    status can be: 'completed', 'unlocked', or 'locked'.
    """
    if status == "completed":
        icon = "✅"
        suffix = ""
        color = GREEN
    elif status == "unlocked":
        icon = "🔓"
        suffix = f" {YELLOW}← NEXT{RESET}"
        color = CYAN
    else:
        icon = "🔒"
        suffix = ""
        color = DIM

    return f"  {icon} {color}{BOLD}{number}. {title}{RESET}{suffix}"
