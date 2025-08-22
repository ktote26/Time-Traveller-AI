from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import random
import re
from typing import Dict, List, Optional

app = FastAPI(title="TimeTravelerAI - Smart Offline", description="Your intelligent offline guide through time")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Question(BaseModel):
    question: str

# ============= SMART RESPONSE SYSTEM =============

class TimeTravelResponse:
    def __init__(self):
        self.styles = ["educational", "mysterious", "funny"]
        
    def is_time_related(self, question: str) -> bool:
        """Check if question is about time, history, or future - very broad detection"""
        time_indicators = [
            # Direct time words
            "time", "history", "historical", "past", "future", "ancient", "old", "modern",
            # Time periods
            "century", "decade", "year", "era", "period", "age", "days", 
            # Question words about time
            "when", "what happened", "how long", "back then", "in the past", "long ago",
            # Historical concepts
            "civilization", "empire", "kingdom", "war", "battle", "revolution",
            "discovery", "invention", "culture", "tradition", "ancestor",
            # Future concepts  
            "will be", "going to", "prediction", "tomorrow", "next", "upcoming", "later",
            # Specific eras (loose matching)
            "stone", "bronze", "iron", "medieval", "renaissance", "industrial", "victorian",
            # Places with historical context
            "rome", "egypt", "greece", "babylon", "aztec", "maya", "inca", "viking",
            # Historical figures (common ones)
            "caesar", "napoleon", "leonardo", "shakespeare", "cleopatra", "alexander"
        ]
        
        question_lower = question.lower()
        
        # Direct matches
        if any(indicator in question_lower for indicator in time_indicators):
            return True
            
        # Year detection (1000-2999)
        if re.search(r'\b(1|2)\d{3}\b', question_lower):
            return True
            
        # Century detection (1st, 2nd, 21st, etc.)
        if re.search(r'\b\d+(st|nd|rd|th)\s*century\b', question_lower):
            return True
            
        # BC/AD detection
        if re.search(r'\b(bc|ad|bce|ce)\b', question_lower):
            return True
            
        return False
    
    def detect_time_context(self, question: str) -> str:
        """Detect what kind of time context the question is about"""
        q = question.lower()
        
        # Prehistoric era
        if any(word in q for word in ["dinosaur", "caveman", "stone age", "prehistoric", "evolution", "fossil"]):
            return "prehistoric"
            
        # Ancient civilizations
        if any(word in q for word in ["ancient", "egypt", "rome", "greece", "babylon", "pharaoh", "caesar", "pyramid"]):
            return "ancient"
            
        # Medieval period
        if any(word in q for word in ["medieval", "knight", "castle", "crusade", "viking", "feudal", "plague", "middle ages"]):
            return "medieval"
            
        # Renaissance/Early Modern
        if any(word in q for word in ["renaissance", "leonardo", "michelangelo", "shakespeare", "printing", "columbus"]):
            return "renaissance"
            
        # Industrial era
        if any(word in q for word in ["industrial", "steam", "factory", "railroad", "victorian", "invention"]):
            return "industrial"
            
        # Recent history (1800s-1900s)
        if any(word in q for word in ["war", "revolution", "napoleon", "lincoln", "hitler", "ww1", "ww2", "cold war"]):
            return "recent_history"
            
        # Future
        if any(word in q for word in ["future", "will", "going to", "prediction", "tomorrow", "next century", "space", "ai", "robot"]):
            return "future"
            
        # General past
        if any(word in q for word in ["past", "history", "ago", "before", "old days", "back then", "ancestors"]):
            return "general_past"
            
        # Check for specific years
        if re.search(r'\b(1|2)\d{3}\b', q):
            year_match = re.search(r'\b(1|2)(\d{3})\b', q)
            if year_match:
                year = int(year_match.group(0))
                if year < 500:
                    return "ancient"
                elif year < 1500:
                    return "medieval"
                elif year < 1800:
                    return "renaissance"
                elif year < 1950:
                    return "industrial"
                elif year < 2000:
                    return "recent_history"
                else:
                    return "future"
        
        return "general_time"
    
    def generate_response(self, question: str, context: str) -> Dict[str, str]:
        """Generate appropriate response based on context"""
        style = random.choice(self.styles)
        
        responses = {
            "prehistoric": {
                "educational": [
                    "The prehistoric era spans millions of years before written history. Early humans developed tools, language, and art during this time.",
                    "Dinosaurs dominated Earth for over 160 million years before going extinct 65 million years ago, long before humans appeared.",
                    "The Stone Age saw humans develop agriculture, which changed everything - from nomadic hunters to settled civilizations."
                ],
                "mysterious": [
                    "In the mists of prehistory, ancient creatures ruled a world we can barely imagine...",
                    "Cave paintings whisper secrets of our ancestors' spiritual connection to the natural world...",
                    "The extinction mysteries of the past hold clues to survival in our changing world..."
                ],
                "funny": [
                    "Prehistoric humans had no smartphones but somehow managed to paint better than most of us!",
                    "Dinosaurs: Earth's first experiment with 'go big or go home' - and they went home!",
                    "Cavemen didn't actually live in caves much - that's just where their graffiti survived!"
                ]
            },
            
            "ancient": {
                "educational": [
                    "Ancient civilizations like Egypt, Mesopotamia, and the Indus Valley created the foundations of human society.",
                    "The Roman Empire connected three continents and established legal, architectural, and governmental systems still used today.",
                    "Ancient Greece gave us democracy, philosophy, theater, and the Olympic Games."
                ],
                "mysterious": [
                    "Ancient temples align perfectly with celestial events, suggesting knowledge we're still rediscovering...",
                    "The Library of Alexandria contained the wisdom of the ancient world - imagine what was lost in its flames...",
                    "Hieroglyphs and ancient scripts hold secrets that continue to puzzle archaeologists today..."
                ],
                "funny": [
                    "Ancient Romans had central heating but thought tomatoes were poisonous - priorities!",
                    "Egyptian makeup wasn't just for looks - it actually helped prevent eye infections!",
                    "Ancient Greeks invented the vending machine... for holy water. Talk about divine convenience!"
                ]
            },
            
            "medieval": {
                "educational": [
                    "The Medieval period saw the rise of feudalism, the spread of Christianity and Islam, and significant technological advances.",
                    "Medieval innovations include the heavy plow, windmills, eyeglasses, and mechanical clocks.",
                    "The Crusades and trade routes like the Silk Road connected distant cultures and spread ideas."
                ],
                "mysterious": [
                    "Medieval alchemists sought to transform lead into gold and discover the elixir of life...",
                    "Gothic cathedrals reached toward heaven with architectural secrets that still inspire wonder...",
                    "The Knights Templar accumulated vast wealth and knowledge before mysteriously disappearing overnight..."
                ],
                "funny": [
                    "Medieval people didn't live in constant darkness - they just went to bed when the sun did!",
                    "Knights needed help getting on their horses - armor fashion was not practical fashion!",
                    "Medieval medicine: 'You have a headache? Let's drill a hole in your skull!' Surprisingly, some patients survived!"
                ]
            },
            
            "renaissance": {
                "educational": [
                    "The Renaissance marked a rebirth of learning, art, and scientific discovery after the Medieval period.",
                    "Printing press invention revolutionized knowledge sharing and increased literacy across Europe.",
                    "Renaissance artists like Leonardo da Vinci combined art with science and engineering."
                ],
                "mysterious": [
                    "Leonardo's notebooks contain designs for flying machines centuries before flight was achieved...",
                    "Renaissance patrons like the Medici family wielded art and culture as tools of power and influence...",
                    "The era's greatest minds sought to unlock the secrets of human anatomy and the cosmos..."
                ],
                "funny": [
                    "Renaissance artists were the original multitaskers - painter, inventor, scientist, and philosopher all in one!",
                    "The Mona Lisa has no eyebrows because Renaissance fashion was to pluck them all off!",
                    "Shakespeare invented over 1700 words we still use - he literally couldn't find the words, so he made them up!"
                ]
            },
            
            "industrial": {
                "educational": [
                    "The Industrial Revolution transformed human society from agriculture-based to manufacturing-based.",
                    "Steam power and mechanization increased production capacity and changed how people worked and lived.",
                    "Railroads and telegraphs shrank the world and connected distant places like never before."
                ],
                "mysterious": [
                    "The rapid changes of industrialization created new social classes and reshaped human destiny...",
                    "Victorian innovations in photography captured ghosts of the past for the first time...",
                    "The era's great inventors raced to harness electricity and unlock the power of the atom..."
                ],
                "funny": [
                    "Early cars had to be preceded by a person with a red flag to warn horses - talk about mixed signals!",
                    "Victorian ladies wore bustles so big they needed special chairs with cutouts to sit down!",
                    "The first computers were people - 'computer' was a job title for humans who did calculations!"
                ]
            },
            
            "recent_history": {
                "educational": [
                    "The 20th century saw two world wars, the rise and fall of empires, and unprecedented technological progress.",
                    "Social movements for civil rights, women's suffrage, and workers' rights reshaped society.",
                    "The space race and scientific breakthroughs expanded human understanding of the universe."
                ],
                "mysterious": [
                    "The 20th century's rapid changes left many questioning what progress really means for humanity...",
                    "Cold War secrets and espionage created a world of hidden truths and classified mysteries...",
                    "The atomic age brought both incredible power and the shadow of potential destruction..."
                ],
                "funny": [
                    "People in the 1950s thought we'd have flying cars by 2000. Instead, we got smartphones and argue about them!",
                    "The Y2K bug had everyone preparing for the apocalypse - turns out computers just needed a nap!",
                    "Past predictions: 'By 2020, we'll work 3-hour days!' Reality: 'You're working from home 24/7 now!'"
                ]
            },
            
            "future": {
                "educational": [
                    "Future technological advances may include artificial general intelligence, fusion power, and interplanetary colonies.",
                    "Climate change will likely drive innovation in renewable energy and environmental restoration technologies.",
                    "Genetic engineering and life extension could fundamentally change the human experience."
                ],
                "mysterious": [
                    "The future shimmers with possibilities we can barely imagine today...",
                    "Artificial intelligence may evolve beyond human comprehension, becoming something entirely new...",
                    "Space exploration could reveal we are not alone in the universe - or confirm that we are..."
                ],
                "funny": [
                    "Future prediction: Your smart fridge will judge your midnight snack choices and post about them!",
                    "In the future, robots will do all the work while humans argue about who gets credit for the robots' achievements!",
                    "Flying cars are always 'just 20 years away' - they've been 20 years away for the past 60 years!"
                ]
            },
            
            "general_past": {
                "educational": [
                    "Human history is a continuous story of adaptation, innovation, and cultural evolution.",
                    "Each generation builds upon the knowledge and achievements of those who came before.",
                    "Historical patterns often repeat, offering lessons for understanding our present and future."
                ],
                "mysterious": [
                    "The past is filled with stories of ordinary people who changed the world in extraordinary ways...",
                    "Lost civilizations and forgotten knowledge remind us how much of history remains mysterious...",
                    "Every family has ancestors whose stories of survival and triumph led to our existence today..."
                ],
                "funny": [
                    "People in every era thought they were living in 'modern times' - just like we do now!",
                    "Historical fashion proves that every generation thinks the previous one dressed ridiculously!",
                    "The 'good old days' were usually only good if you survived the diseases, wars, and lack of indoor plumbing!"
                ]
            },
            
            "general_time": {
                "educational": [
                    "Time is humanity's most precious resource - how we understand and use it shapes civilization.",
                    "Different cultures have developed unique ways of measuring and thinking about time throughout history.",
                    "The concept of historical progress suggests that human knowledge and capability generally improve over time."
                ],
                "mysterious": [
                    "Time flows like a river, carrying the dreams and stories of countless generations...",
                    "Each moment contains the seeds of all possible futures waiting to unfold...",
                    "The past, present, and future are all connected in ways we're only beginning to understand..."
                ],
                "funny": [
                    "Time travel is easy - we're all traveling into the future at a rate of one second per second!",
                    "Humans are the only species that invented deadlines and then complain about them constantly!",
                    "Time management tip from history: People got more done before they had 47 different apps to manage their time!"
                ]
            }
        }
        
        if context not in responses:
            context = "general_time"
            
        response_text = random.choice(responses[context][style])
        return {
            "answer": f"⏳ TimeTravelerAI ({style.title()}): {response_text}",
            "context": context,
            "style": style
        }

# Initialize the response system
time_traveler = TimeTravelResponse()

@app.post("/ask")
async def ask_question(data: Question):
    user_q = data.question.strip()
    
    if not user_q:
        return {"answer": "🤔 Please ask me something about time, history, or the future!"}
    
    # Check if question is time-related (very flexible)
    if not time_traveler.is_time_related(user_q):
        return {
            "answer": "⏳ I'm TimeTravelerAI! I specialize in matters of time, history, and the future. Try asking about historical events, time periods, or what might happen in the years to come!"
        }
    
    # Detect context and generate response
    context = time_traveler.detect_time_context(user_q)
    response = time_traveler.generate_response(user_q, context)
    
    return response

@app.get("/")
async def root():
    return {
        "message": "TimeTravelerAI is ready to guide you through time!", 
        "status": "active",
        "mode": "Smart Offline - Handles any time-related question"
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy", 
        "online_ai": False,
        "mode": "smart_offline",
        "capabilities": [
            "flexible_question_handling", 
            "context_detection", 
            "educational_responses",
            "mysterious_responses", 
            "humorous_responses"
        ]
    }