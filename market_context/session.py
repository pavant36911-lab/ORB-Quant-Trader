from enum import Enum, auto
from datetime import datetime, time


class SessionPhase(Enum):
    """
    Trading session phases.
    Single source of truth for SessionContext.
    """

    PRE_MARKET = auto()
    ORB_INITIAL = auto()
    ORB_FINAL = auto()
    ENTRY = auto()
    EXIT_MANAGEMENT = auto()
    FORCE_EXIT = auto()
    CLOSED = auto()


class SessionContext:
    """
    Session Context

    Responsibility:
        Determine the current trading session.

    Single Source of Truth:
        self.phase

    All behaviour is derived from self.phase.
    """

    def __init__(self, phase: SessionPhase):
        self.phase = phase

    @classmethod
    def from_time(cls, current_time=None):
        """
        Factory method.

        Creates a SessionContext based on the supplied time.
        If no time is supplied, current system time is used.
        """

        if current_time is None:
            current_time = datetime.now().time()

        phase = cls._determine_phase(current_time)

        return cls(phase)

    @staticmethod
    def _determine_phase(current_time):
        """
        Converts a clock time into a SessionPhase.
        """

        if current_time < time(9, 15):
            return SessionPhase.PRE_MARKET

        elif current_time < time(9, 20):
            return SessionPhase.ORB_INITIAL

        elif current_time < time(9, 30):
            return SessionPhase.ORB_FINAL

        elif current_time < time(14, 0):
            return SessionPhase.ENTRY

        elif current_time < time(14, 30):
            return SessionPhase.EXIT_MANAGEMENT

        elif current_time < time(15, 30):
            return SessionPhase.FORCE_EXIT

        return SessionPhase.CLOSED

    # -------------------------------------------------
    # Query Methods
    # -------------------------------------------------

    def is_market_open(self):
        return self.phase not in (
            SessionPhase.PRE_MARKET,
            SessionPhase.CLOSED,
        )

    def can_open_new_position(self):
        return self.phase == SessionPhase.ENTRY

    def is_orb(self):
        return self.phase in (
            SessionPhase.ORB_INITIAL,
            SessionPhase.ORB_FINAL,
        )

    def is_orb_initial(self):
        return self.phase == SessionPhase.ORB_INITIAL

    def is_orb_final(self):
        return self.phase == SessionPhase.ORB_FINAL

    def is_exit_management(self):
        return self.phase == SessionPhase.EXIT_MANAGEMENT

    def is_force_exit(self):
        return self.phase == SessionPhase.FORCE_EXIT

    def is_closed(self):
        return self.phase == SessionPhase.CLOSED

    def __str__(self):
        return self.phase.name

    def __repr__(self):
        return f"SessionContext({self.phase.name})"