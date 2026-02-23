from homeassistant.components.sensor import SensorEntity
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from .const import DOMAIN

async def async_setup_entry(hass, entry, async_add_entities):
    coordinator = hass.data[DOMAIN][entry.entry_id]

    async_add_entities([
        LeagueMatchesSensor(coordinator),
        LeagueTableSensor(coordinator)
    ])


class LeagueMatchesSensor(CoordinatorEntity, SensorEntity):

    def __init__(self, coordinator):
        super().__init__(coordinator)
        self._attr_name = "FotMob League Matches"

    @property
    def state(self):
        try:
            return len(self.coordinator.data["matches"]["allMatches"])
        except:
            return None

    @property
    def extra_state_attributes(self):
        return self.coordinator.data.get("matches")


class LeagueTableSensor(CoordinatorEntity, SensorEntity):

    def __init__(self, coordinator):
        super().__init__(coordinator)
        self._attr_name = "FotMob League Table"

    @property
    def state(self):
        try:
            return len(self.coordinator.data["table"][0]["data"]["table"]["all"])
        except:
            return None

    @property
    def extra_state_attributes(self):
        return self.coordinator.data.get("table")
