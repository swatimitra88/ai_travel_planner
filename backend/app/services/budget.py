"""
Budget breakdown service — estimates travel costs per category.
"""
from app.schemas.chat import BudgetBreakdownData


# Rough per-person-per-day estimates in INR by region and travel style
COST_ESTIMATES = {
    "BUDGET": {
        "flight_factor": 0.25,       # 25% of budget on flights
        "accommodation_factor": 0.20,
        "food_factor": 0.20,
        "activities_factor": 0.15,
        "misc_factor": 0.20,
    },
    "MID_RANGE": {
        "flight_factor": 0.30,
        "accommodation_factor": 0.25,
        "food_factor": 0.20,
        "activities_factor": 0.15,
        "misc_factor": 0.10,
    },
    "LUXURY": {
        "flight_factor": 0.25,
        "accommodation_factor": 0.35,
        "food_factor": 0.15,
        "activities_factor": 0.15,
        "misc_factor": 0.10,
    },
}


def calculate_budget_breakdown(
    total_budget: int,
    num_travelers: int,
    duration_days: int,
    travel_style: str = "MID_RANGE"
) -> BudgetBreakdownData:
    """Break down total travel budget into cost categories."""
    factors = COST_ESTIMATES.get(travel_style, COST_ESTIMATES["MID_RANGE"])
    budget_per_person = total_budget // num_travelers if num_travelers > 0 else total_budget

    flight_estimate = int(total_budget * factors["flight_factor"])
    accommodation_estimate = int(total_budget * factors["accommodation_factor"])
    food_estimate = int(total_budget * factors["food_factor"])
    activities_estimate = int(total_budget * factors["activities_factor"])
    misc_estimate = int(total_budget * factors["misc_factor"])

    # Feasibility check — rough minimum per-person-per-day
    min_daily = {"BUDGET": 2000, "MID_RANGE": 5000, "LUXURY": 15000}
    min_needed = min_daily.get(travel_style, 5000) * num_travelers * duration_days
    is_feasible = total_budget >= min_needed

    notes = ""
    if not is_feasible:
        shortfall = min_needed - total_budget
        notes = f"Budget may be tight. You'd need roughly ₹{shortfall:,} more for a comfortable {travel_style.lower()} trip."
    else:
        notes = f"This budget is workable for a {travel_style.lower()} trip of {duration_days} days for {num_travelers} traveler(s)."

    return BudgetBreakdownData(
        total_budget=total_budget,
        num_travelers=num_travelers,
        duration_days=duration_days,
        budget_per_person=budget_per_person,
        flight_estimate=flight_estimate,
        accommodation_estimate=accommodation_estimate,
        food_estimate=food_estimate,
        activities_estimate=activities_estimate,
        misc_estimate=misc_estimate,
        is_feasible=is_feasible,
        notes=notes
    )
