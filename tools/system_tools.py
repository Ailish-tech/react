import psutil
from langchain_community.tools import tool


@tool
def system_status()->str:
    """Returns current CPU, RAM usage, and battery percentage."""
    bat = psutil.sensors_battery()
    bat_str = f"{bat.percent}%" if bat else "N/A"
    return f"CPU: {psutil.cpu_percent()}%, RAM: {psutil.virtual_memory().percent}%, Battery: {bat_str}"
