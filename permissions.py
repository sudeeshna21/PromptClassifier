PERMISSIONS = {
    "Engineering": {
        "github": ["read", "write"],
        "filesystem": ["engineering"]
    },
    "IT": {
        "github": ["read"],
        "filesystem": ["it"]
    },
    "Sales": {
        "github": [],
        "filesystem": ["sales"]
    }
}


def check_permission(persona: str, tool: str, action: str):
    return action in PERMISSIONS.get(persona, {}).get(tool, [])
