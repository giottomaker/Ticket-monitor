
import httpx

API_URL = "https://eticket.railway.uz/api/v3/handbook/trains/list"

HEADERS = {
    "Accept": "application/json",
    "Content-Type": "application/json",
    "Accept-Language": "uz",
    "device-type": "BROWSER",
}


async def search_trains(origin_code, destination_code, date):
    payload = {
        "directions": {
            "forward": {
                "date": date,
                "depStationCode": origin_code,
                "arvStationCode": destination_code
            }
        }
    }

    async with httpx.AsyncClient(timeout=20) as client:
        response = await client.post(
            API_URL,
            json=payload,
            headers=HEADERS
        )
        response.raise_for_status()
        result = response.json()

    trains = (
        result.get("data", {})
        .get("directions", {})
        .get("forward", {})
        .get("trains", [])
    )

    return trains


def get_seat_summary(train):
    summary = {
        "bottom": 0,
        "top": 0,
        "side_bottom": 0,
        "side_top": 0,
        "free_compartments": 0
    }

    for car in train.get("cars", []):
        seats = car.get("seatDetail", {})

        summary["bottom"] += seats.get("down", 0)
        summary["top"] += seats.get("up", 0)
        summary["side_bottom"] += seats.get("lateralDn", 0)
        summary["side_top"] += seats.get("lateralUp", 0)
        summary["free_compartments"] += seats.get("freeComp", 0)

    return summary
