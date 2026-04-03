import subprocess

def send_keys(keys):
    key_map = {
        "command": "command down",
        "shift": "shift down"
    }

    modifiers = [key_map[k] for k in keys[:-1]]

    script = f'''
    tell application "System Events"
        keystroke "{keys[-1]}" using {{{", ".join(modifiers)}}}
    end tell
    '''

    subprocess.run(["osascript", "-e", script])