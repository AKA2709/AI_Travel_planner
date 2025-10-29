from src.chains.itenary_chain import itinerary_chain
from src.utils.logger import get_logger
from src.utils.custom_exception import CustomException

logger = get_logger(__name__)
class Travel_Planner:
    def __init__(self):
       self.messages = []
       self.city = ""
       self.interests = []
       self.itinerary = ""

       logger.info("Travel Planner initialized.")
    def set_travel_details(self, city: str, interests: list):
        try:
            self.city = city
            self.interests = interests
            logger.info(f"Travel details set: City - {city}, Interests - {interests}")
        except Exception as e:
            logger.error("Error setting travel details.")
            raise CustomException(e)
    def generate_itinerary(self, preferences: str) -> str:
        try:
            logger.info("Generating itinerary...")
            self.itinerary = itinerary_chain(self.city, self.interests, preferences)
            logger.info("Itinerary generated successfully.")
            return self.itinerary
        except Exception as e:
            logger.error("Error generating itinerary.")
            raise CustomException(e)