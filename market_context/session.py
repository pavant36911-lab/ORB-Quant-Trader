from datetime import datetime, time


class SessionContext:
    """
    Determines the current trading session and
    what actions are allowed.
    """

    def __init__(self, current_time=None):

        if current_time is None:
            current_time = datetime.now().time()

        self.current_time = current_time

    def get_context(self):

        context = {
            "phase": None,
            "market_open": False,
            "observation_only": False,
            "new_entries_allowed": False,
            "exit_only": False,
        }

        # Before Market
        if self.current_time < time(9, 15):
            context["phase"] = "PRE_MARKET"

        # First 5 Minutes
        elif self.current_time < time(9, 20):
            context["phase"] = "ORB"
            context["market_open"] = True
            context["observation_only"] = True

        # ORB Formation
        elif self.current_time < time(9, 30):
            context["phase"] = "ORB"
            context["market_open"] = True

        # Entry Window
        elif self.current_time < time(14, 0):
            context["phase"] = "ENTRY"
            context["market_open"] = True
            context["new_entries_allowed"] = True

        # Exit Management
        elif self.current_time < time(14, 30):
            context["phase"] = "EXIT"
            context["market_open"] = True
            context["exit_only"] = True

        # No New Entries
        elif self.current_time < time(15, 30):
            context["phase"] = "NO_NEW_ENTRY"
            context["market_open"] = True
            context["exit_only"] = True

        # Market Closed
        else:
            context["phase"] = "CLOSED"

        return context