import enum
from typing import Annotated
from livekit.agents import llm
import logging

logger = logging.getLogger("temperature-control")
logger.setLevel(logging.INFO)

class Zone(enum.Enum):
    LIVING_ROOM = "living_room"
    BEDROOM = "bedroom"
    KITCHEN = "kitchen"
    BATHROOM = "bathroom"
    OFFICE = "office"

class AssitantFnc(llm.FunctionContext):
    def __init__(self) -> None:
        super().__init__()

        self._temperature = {
            Zone.LIVING_ROOM:22,
            Zone.BEDROOM:20,
            Zone.KITCHEN:24,
            Zone.BATHROOM:23,
            Zone.OFFICE:21,
        }    

    @llm.ai_callable(description="get the temperature in a given zone")
    def get_temperature(
        self,
        zone: Annotated[Zone,
                        llm.TypeInfo(description="The specific zone")]
    ):
        logger.info("get temp - zone %s",zone)  
        temp = self._temperature[Zone(zone)]
        return f"The temperature in the {zone} is {temp} degrees Celsius."
    
    @llm.ai_callable(description="set the temperature in a given zone")
    def set_temperature(
        self,
        zone:Annotated[Zone, llm.TypeInfo(description="The specific zone")],
        temp:Annotated[int, llm.TypeInfo(description="The temperature to set in degrees Celsius")]
    ):
        logger.info("set temp - zone %s, temp:%s",zone, temp)
        self._temperature[Zone(zone)] = temp
        return f"The temperature in the {zone} has been set to {temp} degrees Celsius."
