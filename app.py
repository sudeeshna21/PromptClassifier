from classifier import classify_task
from tools import github_read, github_write, filesystem_read
from data import USERS


def run():
    print("=== Task-Based Access Control Demo ===\n")

    user_id = input("Enter user id (eng01 / it01 / sales01): ").strip()
    # Step 1: Validate user
    user = USERS.get(user_id)
    if not user:
        print("\n❌ Invalid user id")
        return
    
    prompt = input("Enter prompt: ").strip()

    # Step 2: Persona ALWAYS comes from user
    persona = user["persona"]
    print("\nDetected Persona:", persona)

    # Step 3: Task comes from prompt
    task = classify_task(prompt)
    print("Detected Task:", task)

    try:
        # Step 4: Execute tools with permission enforcement
        if task == "Feature Development":
            # Feature dev = read + write (Engineering only)
            print(github_read(persona))
            print(github_write(persona))

        elif task == "Incident Resolution":
            # IT investigates → read only
            print(github_read(persona))

        elif task == "Proposal Development":
            # Sales works only with files
            print(filesystem_read(persona))

        print("\n✅ Task completed successfully")

    except PermissionError as e:
        print("\n⛔ Permission Denied:", e)


if __name__ == "__main__":
    run()
