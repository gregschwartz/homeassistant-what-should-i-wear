"""Shared entity helpers for the What Should I Wear? integration."""

from __future__ import annotations

from dataclasses import replace

from homeassistant.config_entries import ConfigSubentry
from homeassistant.const import UnitOfTemperature
from homeassistant.helpers.device_registry import DeviceEntryType, DeviceInfo
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .advisor import Advice, PersonProfile, evaluate
from .const import (
    CONF_JACKET_MAX_TEMP,
    CONF_LONG_SLEEVES_MAX_TEMP,
    CONF_PANTS_MAX_TEMP,
    CONF_RAIN_PROB_THRESHOLD,
    CONF_SANDALS_MIN_TEMP,
    CONF_UMBRELLA_OVER_RAINJACKET,
    DEFAULT_JACKET_MAX_TEMP,
    DEFAULT_LONG_SLEEVES_MAX_TEMP,
    DEFAULT_PANTS_MAX_TEMP,
    DEFAULT_RAIN_PROB_THRESHOLD,
    DEFAULT_SANDALS_MIN_TEMP,
    DEFAULT_UMBRELLA_OVER_RAINJACKET,
    DOMAIN,
)
from .coordinator import WswCoordinator, convert_temperature


def profile_from_subentry(subentry: ConfigSubentry) -> PersonProfile:
    """Build a :class:`PersonProfile` from a person config subentry."""
    data = subentry.data
    return PersonProfile(
        name=subentry.title,
        sandals_min_temp=float(data.get(CONF_SANDALS_MIN_TEMP, DEFAULT_SANDALS_MIN_TEMP)),
        jacket_max_temp=float(data.get(CONF_JACKET_MAX_TEMP, DEFAULT_JACKET_MAX_TEMP)),
        pants_max_temp=float(data.get(CONF_PANTS_MAX_TEMP, DEFAULT_PANTS_MAX_TEMP)),
        long_sleeves_max_temp=float(
            data.get(CONF_LONG_SLEEVES_MAX_TEMP, DEFAULT_LONG_SLEEVES_MAX_TEMP)
        ),
        rain_prob_threshold=float(data.get(CONF_RAIN_PROB_THRESHOLD, DEFAULT_RAIN_PROB_THRESHOLD)),
        umbrella_over_rainjacket=bool(
            data.get(CONF_UMBRELLA_OVER_RAINJACKET, DEFAULT_UMBRELLA_OVER_RAINJACKET)
        ),
    )


def profile_in_unit(profile: PersonProfile, unit: str) -> PersonProfile:
    """Convert a profile's thresholds, which are stored in °C, to another unit."""

    def convert(value: float) -> float:
        return convert_temperature(value, UnitOfTemperature.CELSIUS, unit)

    return replace(
        profile,
        sandals_min_temp=convert(profile.sandals_min_temp),
        jacket_max_temp=convert(profile.jacket_max_temp),
        pants_max_temp=convert(profile.pants_max_temp),
        long_sleeves_max_temp=convert(profile.long_sleeves_max_temp),
    )


class WswPersonEntity(CoordinatorEntity[WswCoordinator]):
    """Base entity bound to a person's device (one config subentry)."""

    _attr_has_entity_name = True

    def __init__(
        self,
        coordinator: WswCoordinator,
        subentry_id: str,
        profile: PersonProfile,
    ) -> None:
        """Initialize the entity."""
        super().__init__(coordinator)
        self._subentry_id = subentry_id
        self._profile = profile
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, subentry_id)},
            name=profile.name,
            manufacturer="pschmitt",
            model="Outfit advisor",
            entry_type=DeviceEntryType.SERVICE,
        )

    @property
    def advice(self) -> Advice | None:
        """Return the current advice for this person, or None when no data."""
        snapshot = self.coordinator.data
        if snapshot is None:
            return None
        return evaluate(snapshot, profile_in_unit(self._profile, snapshot.temperature_unit))

    @property
    def available(self) -> bool:
        """Available only once we have a usable weather snapshot."""
        snapshot = self.coordinator.data
        return super().available and snapshot is not None and snapshot.temp_now is not None
