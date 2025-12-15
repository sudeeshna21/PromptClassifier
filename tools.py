from permissions import check_permission

def github_read(persona):
    if not check_permission(persona, "github", "read"):
        raise PermissionError("GitHub read not allowed")
    return "📦 Read repository content"

def github_write(persona):
    if not check_permission(persona, "github", "write"):
        raise PermissionError("GitHub write not allowed")
    return "✏️ Code updated in repository"

def filesystem_read(persona):
    folder = persona.lower()

    if not check_permission(persona, "filesystem", folder):
        raise PermissionError(f"File access to '{folder}' folder not allowed")

    return f"📁 Reading files from {folder} folder"
