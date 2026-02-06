def detect_risk_signals(user_input):
    text = user_input.lower()

    signals = {
        # Velocity-related risk
        "high_booking_velocity": any(
            phrase in text for phrase in [
                "many bookings",
                "rapid bookings",
                "booking spike",
                "unusual volume"
            ]
        ),

        # Cancellation abuse
        "high_cancellations": any(
            phrase in text for phrase in [
                "cancellations",
                "frequent cancellations",
                "booking abuse"
            ]
        ),

        # Geo / device inconsistency
        "geo_mismatch": any(
            phrase in text for phrase in [
                "vpn",
                "different country",
                "location mismatch",
                "new device"
            ]
        ),

        # Trust-building signals
        "good_history": any(
            phrase in text for phrase in [
                "trusted",
                "old agency",
                "long-term partner",
                "stable history"
            ]
        )
    }

    return signals
