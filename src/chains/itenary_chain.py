from src.config.config import PERPLEXITY_API_KEY
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.chat_models import ChatPerplexity

# Initialize the Perplexity model
llm = ChatPerplexity(
    api_key=PERPLEXITY_API_KEY,
    model="sonar",  # or "sonar_medium_online", etc.
    temperature=0.0
)

# Define the prompt template
itinerary_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert travel planner. Create a detailed itinerary for {city} based on the user's preferences like {interest}."),
    ("human", "Create a travel itinerary for the following preferences: {preferences}")
])

def itinerary_chain(city: list[str], interest: list[str], preferences: str) -> str:
    # Format the prompt with variables
    chain = itinerary_prompt | llm  # Creates a runnable chain

    # Invoke the chain
    response = chain.invoke({
        "city": ", ".join(city),
        "interest": ", ".join(interest),
        "preferences": preferences
    })

    return response.content