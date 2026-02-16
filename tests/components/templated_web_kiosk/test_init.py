"""Test the Templated Web Kiosk init functions."""

from unittest.mock import patch

import pytest

from homeassistant.components.templated_web_kiosk import TemplatedWebKiosk
from homeassistant.core import HomeAssistant

patch("homeassistant.components.templated_web_kiosk.async_setup", return_value=True)


async def test_template_web_view_get(
    hass: HomeAssistant, tmp_path: pytest.TempPathFactory
):
    test_txt = tmp_path / "test.txt"
    test_txt.write_text("test {{ states('sensor.test') }}")
    hass.states.async_set("sensor.test", "mytestresult")
    hass.async_block_till_done()

    my_view = TemplatedWebKiosk(tmp_path)
