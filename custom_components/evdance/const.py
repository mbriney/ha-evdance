"""Constants for the EVDANCE EV Charger integration."""
from __future__ import annotations

from dataclasses import dataclass

DOMAIN = "evdance"

# config keys
CONF_MODE = "mode"
CONF_SERIAL = "serial"
CONF_MODEL = "model"
CONF_HOST = "host"
CONF_PORT = "port"
CONF_USERNAME = "username"
CONF_PASSWORD = "password"

# modes
MODE_LOCAL = "local"
MODE_CLOUD = "cloud"

# defaults
DEFAULT_MODEL = "ACT4002UA2"
DEFAULT_HOST = "mqtt.evdances.com"
DEFAULT_PORT = 1883
DEFAULT_USERNAME = "yccsmart"
MANUFACTURER = "EVDANCE"

MIN_CURRENT = 6
MAX_CURRENT = 40


@dataclass(frozen=True)
class ModelProfile:
    """What differs between charger models."""

    start: int  # on_off value that starts a session
    stop: int  # on_off value that stops a session
    max_current: int  # amps


# The on_off values are NOT the same on every model (issue #1): each entry
# here was confirmed on real hardware. Don't add a model on a guess.
MODEL_PROFILES: dict[str, ModelProfile] = {
    "ACT4002UA2": ModelProfile(start=1, stop=2, max_current=40),  # 240 V
    "ACS1605UA2": ModelProfile(start=2, stop=1, max_current=15),  # 120 V
}
DEFAULT_PROFILE = MODEL_PROFILES[DEFAULT_MODEL]


def model_profile(model: str) -> ModelProfile:
    """Return the profile for a model, or the ACT4002UA2 one if unknown."""
    return MODEL_PROFILES.get(model, DEFAULT_PROFILE)

STATUS_IDLE = 1
STATUS_CONNECTED = 2
STATUS_CHARGING = 3

STATUS_MAP = {
    STATUS_IDLE: "idle",
    STATUS_CONNECTED: "connected",
    STATUS_CHARGING: "charging",
}


def base_topic(model: str, serial: str) -> str:
    """Return the device's base MQTT topic, e.g. ycc/ACT4002UA2/<serial>."""
    return f"ycc/{model}/{serial}"


def signal_update(serial: str) -> str:
    """Dispatcher signal fired when new state arrives for a charger."""
    return f"{DOMAIN}_{serial}_update"
