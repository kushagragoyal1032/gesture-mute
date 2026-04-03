import subprocess
from system.mac_control import send_keys

class MicController:

    def get_active_context(self):
        script = '''
        tell application "System Events"
            set frontApp to name of first application process whose frontmost is true
        end tell

        if frontApp is "Google Chrome" then
            tell application "Google Chrome"
                set tabTitle to title of active tab of front window
            end tell
            return frontApp & "||" & tabTitle

        else if frontApp is "Safari" then
            tell application "Safari"
                set tabTitle to name of front document
            end tell
            return frontApp & "||" & tabTitle

        else
            return frontApp & "||"
        end if
        '''

        output = subprocess.check_output(['osascript', '-e', script]).decode().strip()
        return output.lower()

    def toggle(self):
        context = self.get_active_context()
        print("Context:", context)

        # -----------------------------
        # SMART DETECTION
        # -----------------------------
        if "zoom" in context:
            send_keys(["command", "shift", "a"])
            return "Zoom"

        elif "teams" in context:
            send_keys(["command", "shift", "m"])
            return "Teams"

        elif "meet" in context:
            send_keys(["command", "d"])
            return "Google Meet"

        return "Unknown"