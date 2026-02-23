import logging
import requests
from datetime import timedelta
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed
from .const import DEFAULT_UPDATE_INTERVAL

_LOGGER = logging.getLogger(__name__)

class FotMobLeagueCoordinator(DataUpdateCoordinator):

    def __init__(self, hass, league_id):
        self.league_id = league_id
        super().__init__(
            hass,
            _LOGGER,
            name="FotMob League Coordinator",
            update_interval=timedelta(seconds=DEFAULT_UPDATE_INTERVAL),
        )

    async def _async_update_data(self):
        try:
            url = f"https://www.fotmob.com/api/leagues?id={self.league_id}"
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception as err:
            raise UpdateFailed(f"Error communicating with FotMob API: {err}")
