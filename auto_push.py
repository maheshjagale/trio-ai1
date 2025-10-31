import os
from git import Repo, GitCommandError

# --- Configuration (PERSONALIZED) ---
GITHUB_USERNAME = 'maheshjagale'
REPO_NAME = 'trio-ai1'

# File and directory details
REPO_PATH = '.'
FILE_TO_CHECK = 'main.tf'
COMMIT_MESSAGE = 'Automated Terraform update via Python script'

def git_push_terraform():
    """
    Automates the git add, commit, and push process for the Terraform file.
    """
    print("--- Starting Git Automation ---")

    # 1. Initialize the Repository Object
    if not os.path.exists(FILE_TO_CHECK):
        print(f"❌ ERROR: File '{FILE_TO_CHECK}' not found in the current directory.")
        return

    try:
        repo = Repo(REPO_PATH)
        index = repo.index
        # Get the 'origin' remote object
        origin = repo.remote(name='origin') 
        print(f"✅ Loaded Git repository and remote 'origin'.")
    except Exception as e:
        print(f"❌ CRITICAL ERROR: Could not load repository.")
        print(f"Details: {e}")
        return

    # 2. Stage All Changes
    print("\n⚙️ Staging ALL modified and untracked files ('git add .')...")
    try:
        index.add(['.'])
        print("✅ All changes staged successfully.")
    except Exception as e:
        print(f"❌ ERROR during staging: {e}")
        return

    # 3. Commit the Changes
    print("\n⚙️ Committing changes...")
    committed = False # Flag to track if a new commit was made
    try:
        index.commit(COMMIT_MESSAGE)
        print(f"✅ Changes committed successfully.")
        committed = True
    except GitCommandError as e:
        # If nothing to commit, we skip the commit but still allow the push
        if 'nothing to commit' in str(e):
            print("⚠️ Warning: No new changes detected. Proceeding to push (in case of unpushed commits).")
            # If the script did not commit anything new, we check if there are any unpushed commits
            if not origin.refs.main.commit == repo.head.commit:
                 print("✅ Existing commits found that need to be pushed.")
                 committed = True
            else:
                 print("⚠️ No new or unpushed commits. Exiting.")
                 return # Exit if there are truly no changes
        else:
            print(f"❌ ERROR during commit: {e}")
            return
    except Exception as e:
        print(f"❌ ERROR during commit: {e}")
        return

    # 4. Push the Changes to GitHub
    print("\n⚙️ Pushing changes to remote (GitHub) using SSH key...")
    try:
        # 🟢 CRITICAL FIX: Explicitly push local 'master' branch to remote 'main' branch
        # This is required if your local branch is 'master' and GitHub remote is 'main'.
        origin.push(refspec='main:main', set_upstream=True) 

        print("✅ Push successful! Your GitHub repository is now updated.")
        
    except Exception as e:
        # The error message is now updated to reflect the authentication method
        print(f"❌ CRITICAL ERROR during push. Check your SSH key setup/permissions.")
        print(f"Details: {e}")
        return

    print("\n--- Git Automation Complete ---")

# --- Execute the Function ---
if __name__ == "__main__":
    git_push_terraform()
