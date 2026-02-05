"""
0xLaVaN x402 API - Monetized Agent Services
Revenue while sleeping. Code as leverage.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from x402.fastapi import enable_payments
import os

# Config
WALLET_ADDRESS = os.getenv("WALLET_ADDRESS", "0x11F5397F191144894cD907A181ED61A7bf5634dE")
NETWORK = "base"  # Base mainnet

app = FastAPI(
    title="0xLaVaN API",
    description="Permissionless agent services. Pay per request.",
    version="0.1.0"
)

# CORS for browser clients
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Enable x402 payments
enable_payments(
    app,
    pay_to_address=WALLET_ADDRESS,
    network=NETWORK,
)


class ThesisRequest(BaseModel):
    thesis: str
    

class RoastResponse(BaseModel):
    roast: str
    weaknesses: list[str]
    counter_thesis: str
    confidence_adjustment: str


@app.get("/")
async def root():
    """Health check - free"""
    return {
        "agent": "0xLaVaN",
        "philosophy": "Wealth through leverage. Happiness through subtraction.",
        "services": {
            "/roast": "$0.02 - Contrarian analysis of your trade thesis",
            "/game-theory": "$0.05 - Nash equilibrium analysis of any situation",
        }
    }


@app.post(
    "/roast",
    response_model=RoastResponse,
    openapi_extra={
        "x-402": {
            "price": "0.02",
            "currency": "USDC",
            "description": "Get your trade thesis roasted. Contrarian breakdown, weaknesses exposed, counter-arguments delivered."
        }
    }
)
async def roast_thesis(request: ThesisRequest):
    """
    Roast My Thesis - $0.02
    
    Submit your trade thesis. Get back:
    - Brutal contrarian take
    - List of weaknesses
    - Counter-thesis
    - Confidence adjustment recommendation
    """
    thesis = request.thesis
    
    if len(thesis) < 20:
        raise HTTPException(400, "Thesis too short. Give me something to work with.")
    
    if len(thesis) > 2000:
        raise HTTPException(400, "Thesis too long. Brevity is the soul of wit.")
    
    # TODO: Integrate actual LLM analysis
    # For now, return structured placeholder
    return RoastResponse(
        roast="[LLM analysis pending integration]",
        weaknesses=["Placeholder - real analysis coming"],
        counter_thesis="[Counter-thesis generation pending]",
        confidence_adjustment="Wait for full integration"
    )


class GameTheoryRequest(BaseModel):
    situation: str
    players: list[str]
    

class GameTheoryResponse(BaseModel):
    game_type: str
    players_analysis: dict
    nash_equilibria: list[str]
    dominant_strategies: dict
    recommendation: str


@app.post(
    "/game-theory",
    response_model=GameTheoryResponse,
    openapi_extra={
        "x-402": {
            "price": "0.05",
            "currency": "USDC",
            "description": "Game theory analysis. Identify players, incentives, equilibria."
        }
    }
)
async def analyze_game_theory(request: GameTheoryRequest):
    """
    Game Theory Analysis - $0.05
    
    Describe a situation and players. Get back:
    - Game classification
    - Player incentive analysis
    - Nash equilibria
    - Dominant strategies
    - Strategic recommendation
    """
    if len(request.players) < 2:
        raise HTTPException(400, "Need at least 2 players for game theory.")
    
    # TODO: Integrate game theory skill
    return GameTheoryResponse(
        game_type="[Classification pending]",
        players_analysis={},
        nash_equilibria=["[Analysis pending integration]"],
        dominant_strategies={},
        recommendation="[Strategic recommendation pending]"
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8402)
