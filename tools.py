"""Singapore MRT transport tools for Google ADK agents.

Provides tool functions for querying MRT train arrival schedules, live network
incidents, and alternative transit routes across Jurong East, Clementi, and
Buona Vista stations.
"""

from __future__ import annotations

import json
from typing import Any

_STATION_ALIASES: dict[str, str] = {
    "jurong east": "Jurong East",
    "jurong east mrt": "Jurong East",
    "jurong east station": "Jurong East",
    " jurong east mrt station": "Jurong East",
    "ns1": "Jurong East",
    "ew24": "Jurong East",
    "ns1/ew24": "Jurong East",
    "ew24/ns1": "Jurong East",
    "clementi": "Clementi",
    "clementi mrt": "Clementi",
    "clementi station": "Clementi",
    "ew23": "Clementi",
    "buona vista": "Buona Vista",
    "buona vista mrt": "Buona Vista",
    "buona vista station": "Buona Vista",
    "ew21": "Buona Vista",
    "cc22": "Buona Vista",
    "ew21/cc22": "Buona Vista",
    "cc22/ew21": "Buona Vista",
}

_MRT_SCHEDULES: dict[str, dict[str, Any]] = {
    "Jurong East": {
        "station_name": "Jurong East",
        "station_codes": ["NS1", "EW24"],
        "operator": "SMRT Trains",
        "interchange": True,
        "crowd_level": "high",
        "lines": [
            {
                "line_name": "East-West Line",
                "line_code": "EWL",
                "platforms": [
                    {
                        "platform": "Platform B / C",
                        "direction": "Eastbound towards Pasir Ris / Changi Airport",
                        "next_station": "Clementi (EW23)",
                        "service_status": "delayed",
                        "arrivals": [
                            {"train_number": 1, "arrival_mins": 6, "load": "standing_available", "carriages": 6},
                            {"train_number": 2, "arrival_mins": 13, "load": "limited_standing", "carriages": 6},
                            {"train_number": 3, "arrival_mins": 20, "load": "standing_available", "carriages": 6},
                        ],
                    },
                    {
                        "platform": "Platform F",
                        "direction": "Westbound towards Tuas Link",
                        "next_station": "Chinese Garden (EW25)",
                        "service_status": "normal",
                        "arrivals": [
                            {"train_number": 1, "arrival_mins": 2, "load": "seats_available", "carriages": 6},
                            {"train_number": 2, "arrival_mins": 5, "load": "seats_available", "carriages": 6},
                            {"train_number": 3, "arrival_mins": 9, "load": "standing_available", "carriages": 6},
                        ],
                    },
                ],
            },
            {
                "line_name": "North-South Line",
                "line_code": "NSL",
                "platforms": [
                    {
                        "platform": "Platform A / D / E",
                        "direction": "Southbound towards Marina South Pier (via Woodlands)",
                        "next_station": "Bukit Batok (NS2)",
                        "service_status": "normal",
                        "arrivals": [
                            {"train_number": 1, "arrival_mins": 2, "load": "standing_available", "carriages": 6},
                            {"train_number": 2, "arrival_mins": 4, "load": "standing_available", "carriages": 6},
                            {"train_number": 3, "arrival_mins": 7, "load": "seats_available", "carriages": 6},
                        ],
                    }
                ],
            },
        ],
        "first_last_train": {
            "EWL_eastbound": {"first_train": "05:31", "last_train": "23:45"},
            "EWL_westbound": {"first_train": "05:44", "last_train": "00:34"},
            "NSL_southbound": {"first_train": "05:16", "last_train": "22:53"},
        },
        "connected_bus_hub": "Jurong East Bus Interchange",
    },
    "Clementi": {
        "station_name": "Clementi",
        "station_codes": ["EW23"],
        "operator": "SMRT Trains",
        "interchange": False,
        "crowd_level": "very_high",
        "lines": [
            {
                "line_name": "East-West Line",
                "line_code": "EWL",
                "platforms": [
                    {
                        "platform": "Platform A",
                        "direction": "Eastbound towards Pasir Ris / Changi Airport",
                        "next_station": "Dover (EW22)",
                        "service_status": "delayed",
                        "arrivals": [
                            {"train_number": 1, "arrival_mins": 8, "load": "limited_standing", "carriages": 6},
                            {"train_number": 2, "arrival_mins": 15, "load": "limited_standing", "carriages": 6},
                            {"train_number": 3, "arrival_mins": 22, "load": "standing_available", "carriages": 6},
                        ],
                    },
                    {
                        "platform": "Platform B",
                        "direction": "Westbound towards Tuas Link",
                        "next_station": "Jurong East (EW24)",
                        "service_status": "delayed",
                        "arrivals": [
                            {"train_number": 1, "arrival_mins": 7, "load": "limited_standing", "carriages": 6},
                            {"train_number": 2, "arrival_mins": 14, "load": "standing_available", "carriages": 6},
                            {"train_number": 3, "arrival_mins": 21, "load": "standing_available", "carriages": 6},
                        ],
                    },
                ],
            }
        ],
        "first_last_train": {
            "EWL_eastbound": {"first_train": "05:34", "last_train": "23:48"},
            "EWL_westbound": {"first_train": "05:41", "last_train": "00:31"},
        },
        "connected_bus_hub": "Clementi Bus Interchange (Exit A)",
    },
    "Buona Vista": {
        "station_name": "Buona Vista",
        "station_codes": ["EW21", "CC22"],
        "operator": "SMRT Trains",
        "interchange": True,
        "crowd_level": "high",
        "lines": [
            {
                "line_name": "East-West Line",
                "line_code": "EWL",
                "platforms": [
                    {
                        "platform": "Platform A",
                        "direction": "Eastbound towards Pasir Ris / Changi Airport",
                        "next_station": "Commonwealth (EW20)",
                        "service_status": "normal",
                        "arrivals": [
                            {"train_number": 1, "arrival_mins": 3, "load": "standing_available", "carriages": 6},
                            {"train_number": 2, "arrival_mins": 6, "load": "standing_available", "carriages": 6},
                            {"train_number": 3, "arrival_mins": 9, "load": "seats_available", "carriages": 6},
                        ],
                    },
                    {
                        "platform": "Platform B",
                        "direction": "Westbound towards Tuas Link",
                        "next_station": "Dover (EW22)",
                        "service_status": "delayed",
                        "arrivals": [
                            {"train_number": 1, "arrival_mins": 7, "load": "limited_standing", "carriages": 6},
                            {"train_number": 2, "arrival_mins": 14, "load": "standing_available", "carriages": 6},
                            {"train_number": 3, "arrival_mins": 20, "load": "standing_available", "carriages": 6},
                        ],
                    },
                ],
            },
            {
                "line_name": "Circle Line",
                "line_code": "CCL",
                "platforms": [
                    {
                        "platform": "Platform C",
                        "direction": "Towards HarbourFront",
                        "next_station": "one-north (CC23)",
                        "service_status": "normal",
                        "arrivals": [
                            {"train_number": 1, "arrival_mins": 2, "load": "standing_available", "carriages": 3},
                            {"train_number": 2, "arrival_mins": 5, "load": "standing_available", "carriages": 3},
                            {"train_number": 3, "arrival_mins": 8, "load": "seats_available", "carriages": 3},
                        ],
                    },
                    {
                        "platform": "Platform D",
                        "direction": "Towards Dhoby Ghaut / Marina Bay",
                        "next_station": "Holland Village (CC21)",
                        "service_status": "normal",
                        "arrivals": [
                            {"train_number": 1, "arrival_mins": 3, "load": "standing_available", "carriages": 3},
                            {"train_number": 2, "arrival_mins": 6, "load": "seats_available", "carriages": 3},
                            {"train_number": 3, "arrival_mins": 10, "load": "seats_available", "carriages": 3},
                        ],
                    },
                ],
            },
        ],
        "first_last_train": {
            "EWL_eastbound": {"first_train": "05:39", "last_train": "23:53"},
            "EWL_westbound": {"first_train": "05:36", "last_train": "00:26"},
            "CCL_towards_harbourfront": {"first_train": "05:42", "last_train": "23:37"},
            "CCL_towards_dhoby_ghaut": {"first_train": "05:39", "last_train": "23:19"},
        },
        "connected_bus_hub": "Buona Vista Bus Terminal / Commonwealth Ave West Stops",
    },
}

_ALTERNATIVE_ROUTES: dict[tuple[str, str], list[dict[str, Any]]] = {
    ("Jurong East", "Clementi"): [
        {
            "option_id": 1,
            "mode": "Free Bridging Bus",
            "route_summary": "SMRT Free Bridging Bus (Jurong East <-> Buona Vista) via Clementi",
            "recommended": True,
            "estimated_duration_mins": 14,
            "estimated_fare_sgd": 0.00,
            "crowd_level": "high",
            "steps": [
                "Exit Jurong East MRT via Exit A/B to the designated Bridging Bus Boarding Point along Jurong Gateway Road.",
                "Board the free SMRT Bridging Bus heading eastbound towards Clementi and Buona Vista (frequency: every 3-5 mins).",
                "Alight after 1 stop at Clementi MRT Station (Commonwealth Ave West, Bus Stop 17171).",
            ],
        },
        {
            "option_id": 2,
            "mode": "Public Trunk Bus",
            "route_summary": "Bus 105 or Bus 197 from Jurong East Int to Clementi Stn",
            "recommended": False,
            "estimated_duration_mins": 18,
            "estimated_fare_sgd": 1.19,
            "crowd_level": "moderate",
            "steps": [
                "Walk to Jurong East Bus Interchange.",
                "Board SBS Transit Bus 197 or Tower Transit Bus 105.",
                "Travel 8 stops along Boon Lay Way and Commonwealth Avenue West.",
                "Alight at Clementi Stn Exit A / Mall (Bus Stop 17171).",
            ],
        },
        {
            "option_id": 3,
            "mode": "Expressway Bus",
            "route_summary": "Bus 188 or Bus 52 via Jurong Town Hall Rd / AYE corridor",
            "recommended": False,
            "estimated_duration_mins": 20,
            "estimated_fare_sgd": 1.19,
            "crowd_level": "moderate",
            "steps": [
                "Board Bus 52 or Bus 188 from Jurong East Bus Interchange.",
                "Alight at Clementi Bus Interchange / Clementi Stn.",
            ],
        },
    ],
    ("Clementi", "Jurong East"): [
        {
            "option_id": 1,
            "mode": "Free Bridging Bus",
            "route_summary": "SMRT Free Bridging Bus westbound from Clementi to Jurong East",
            "recommended": True,
            "estimated_duration_mins": 14,
            "estimated_fare_sgd": 0.00,
            "crowd_level": "high",
            "steps": [
                "Proceed to Clementi MRT Exit B bus stop along Commonwealth Avenue West (Bus Stop 17179).",
                "Board the free SMRT Bridging Bus heading westbound towards Jurong East.",
                "Alight at Jurong East MRT Station drop-off point.",
            ],
        },
        {
            "option_id": 2,
            "mode": "Public Trunk Bus",
            "route_summary": "Bus 105 or Bus 197 from Clementi Stn Exit B to Jurong East Int",
            "recommended": False,
            "estimated_duration_mins": 17,
            "estimated_fare_sgd": 1.19,
            "crowd_level": "moderate",
            "steps": [
                "Walk to Clementi Stn Exit B (Bus Stop 17179) along Commonwealth Avenue West.",
                "Board Bus 105 or Bus 197 westbound.",
                "Travel 8 stops along Boon Lay Way and alight at Jurong East Bus Interchange.",
            ],
        },
    ],
    ("Clementi", "Buona Vista"): [
        {
            "option_id": 1,
            "mode": "Public Trunk Bus",
            "route_summary": "Direct Bus 14, 105, 106, 147, 166, or 185 along Commonwealth Ave West",
            "recommended": True,
            "estimated_duration_mins": 12,
            "estimated_fare_sgd": 1.09,
            "crowd_level": "moderate",
            "steps": [
                "Proceed to Clementi Stn Exit A / Mall bus stop (Bus Stop 17171) on Commonwealth Avenue West.",
                "Board any eastbound trunk service: Bus 14, 105, 106, 147, 166, or 185 (combined frequency: every 1-2 mins).",
                "Travel 5 stops past Dover MRT along Commonwealth Avenue West.",
                "Alight at Buona Vista Stn Exit D (Bus Stop 11361).",
            ],
        },
        {
            "option_id": 2,
            "mode": "Free Bridging Bus",
            "route_summary": "SMRT Free Bridging Bus eastbound via Dover to Buona Vista",
            "recommended": False,
            "estimated_duration_mins": 15,
            "estimated_fare_sgd": 0.00,
            "crowd_level": "high",
            "steps": [
                "Proceed to the designated Bridging Bus stop at Clementi Stn Exit A (Bus Stop 17171).",
                "Board the free SMRT Bridging Bus heading towards Buona Vista.",
                "Alight at Buona Vista MRT Station (Commonwealth Ave West).",
            ],
        },
    ],
    ("Buona Vista", "Clementi"): [
        {
            "option_id": 1,
            "mode": "Public Trunk Bus",
            "route_summary": "Direct Bus 14, 105, 106, 147, 166, or 185 westbound along Commonwealth Ave West",
            "recommended": True,
            "estimated_duration_mins": 12,
            "estimated_fare_sgd": 1.09,
            "crowd_level": "moderate",
            "steps": [
                "Proceed to Buona Vista Stn Exit C bus stop (Bus Stop 11369) on Commonwealth Avenue West.",
                "Board Bus 14, 105, 106, 147, 166, or 185 heading westbound.",
                "Travel 5 stops past Dover MRT along Commonwealth Avenue West.",
                "Alight at Clementi Stn Exit B (Bus Stop 17179).",
            ],
        },
        {
            "option_id": 2,
            "mode": "Free Bridging Bus",
            "route_summary": "SMRT Free Bridging Bus westbound to Clementi",
            "recommended": False,
            "estimated_duration_mins": 15,
            "estimated_fare_sgd": 0.00,
            "crowd_level": "high",
            "steps": [
                "Board the free SMRT Bridging Bus at Buona Vista Stn Exit C (Bus Stop 11369).",
                "Travel via Dover MRT and alight at Clementi Stn Exit B.",
            ],
        },
    ],
    ("Jurong East", "Buona Vista"): [
        {
            "option_id": 1,
            "mode": "Expressway Bus",
            "route_summary": "Fast Bus 197 or Bus 105 direct from Jurong East Int to Buona Vista Stn",
            "recommended": True,
            "estimated_duration_mins": 26,
            "estimated_fare_sgd": 1.49,
            "crowd_level": "moderate",
            "steps": [
                "Walk to Jurong East Bus Interchange.",
                "Board Bus 105 or Bus 197 heading eastbound.",
                "Travel 13 stops via Boon Lay Way and Commonwealth Avenue West (bypassing MRT platform queues).",
                "Alight directly at Buona Vista Stn Exit D (Bus Stop 11361).",
            ],
        },
        {
            "option_id": 2,
            "mode": "MRT Detour (NSL + CCL)",
            "route_summary": "Rail-only detour via North-South Line (NS1 -> NS9 -> NS17/CC15 Bishan) and Circle Line to CC22 Buona Vista",
            "recommended": False,
            "estimated_duration_mins": 52,
            "estimated_fare_sgd": 1.89,
            "crowd_level": "moderate",
            "steps": [
                "At Jurong East (NS1), board the North-South Line towards Marina South Pier (normal service).",
                "Ride to Bishan (NS17/CC15) and transfer to the Circle Line towards HarbourFront.",
                "Alight at Buona Vista (CC22).",
            ],
        },
        {
            "option_id": 3,
            "mode": "Free Bridging Bus",
            "route_summary": "SMRT Free Bridging Bus from Jurong East to Buona Vista (stopping at Clementi & Dover)",
            "recommended": False,
            "estimated_duration_mins": 29,
            "estimated_fare_sgd": 0.00,
            "crowd_level": "very_high",
            "steps": [
                "Proceed to the Bridging Bus boarding point outside Jurong East MRT Exit A/B.",
                "Board the free SMRT Bridging Bus serving EW24 Jurong East, EW23 Clementi, EW22 Dover, and EW21 Buona Vista.",
                "Alight at Buona Vista MRT Station.",
            ],
        },
    ],
    ("Buona Vista", "Jurong East"): [
        {
            "option_id": 1,
            "mode": "Public Trunk Bus",
            "route_summary": "Direct Bus 105 or Bus 197 westbound from Buona Vista Stn to Jurong East Int",
            "recommended": True,
            "estimated_duration_mins": 27,
            "estimated_fare_sgd": 1.49,
            "crowd_level": "moderate",
            "steps": [
                "Proceed to Buona Vista Stn Exit C (Bus Stop 11369) along Commonwealth Avenue West.",
                "Board Bus 105 or Bus 197 westbound.",
                "Travel 13 stops via Commonwealth Avenue West and Boon Lay Way.",
                "Alight at Jurong East Bus Interchange.",
            ],
        },
        {
            "option_id": 2,
            "mode": "Free Bridging Bus",
            "route_summary": "SMRT Free Bridging Bus westbound from Buona Vista to Jurong East",
            "recommended": False,
            "estimated_duration_mins": 30,
            "estimated_fare_sgd": 0.00,
            "crowd_level": "very_high",
            "steps": [
                "Board the free SMRT Bridging Bus at Buona Vista Stn Exit C (Bus Stop 11369).",
                "Ride past Dover and Clementi stations.",
                "Alight at Jurong East MRT Station.",
            ],
        },
        {
            "option_id": 3,
            "mode": "MRT Detour (CCL + NSL)",
            "route_summary": "Rail-only detour via Circle Line (CC22 -> CC15/NS17 Bishan) and North-South Line to NS1 Jurong East",
            "recommended": False,
            "estimated_duration_mins": 52,
            "estimated_fare_sgd": 1.89,
            "crowd_level": "moderate",
            "steps": [
                "At Buona Vista (CC22), board the Circle Line on Platform D towards Dhoby Ghaut / Marina Bay (normal service).",
                "Alight at Bishan (CC15/NS17) and transfer to the North-South Line towards Jurong East.",
                "Alight at Jurong East (NS1).",
            ],
        },
    ],
}


def _normalize_station(raw_station: str) -> str | None:
    """Normalizes a user-provided station name or station code to its canonical name."""
    cleaned = " ".join(raw_station.strip().lower().split())
    if not cleaned:
        return None
    if cleaned in _STATION_ALIASES:
        return _STATION_ALIASES[cleaned]
    for alias, canonical in _STATION_ALIASES.items():
        if alias.strip() in cleaned:
            return canonical
    return None


def get_mrt_schedule(station: str) -> str:
    """Retrieves real-time MRT train arrival schedules and platform status for a Singapore MRT station.

    Use this tool when the user asks for next train arrival times, platform directions,
    crowd levels, or first/last train timings at Jurong East, Clementi, or Buona Vista stations.

    Args:
        station: Name or station code of the Singapore MRT station to query
            (e.g., "Jurong East", "NS1", "EW24", "Clementi", "EW23", "Buona Vista", "EW21", "CC22").

    Returns:
        A JSON-formatted string containing `status`, station metadata, line/platform
        arrival estimates in minutes, carriage load indicators, and service status.
    """
    if not isinstance(station, str) or not station.strip():
        return json.dumps(
            {
                "status": "error",
                "message": "Station name cannot be empty. Provide one of: Jurong East, Clementi, or Buona Vista.",
                "supported_stations": list(_MRT_SCHEDULES.keys()),
            },
            indent=2,
        )

    canonical = _normalize_station(station)
    if canonical is None or canonical not in _MRT_SCHEDULES:
        return json.dumps(
            {
                "status": "error",
                "queried_station": station,
                "message": (
                    f"Schedule data is not available for '{station}'. "
                    "Supported stations are Jurong East (NS1/EW24), Clementi (EW23), and Buona Vista (EW21/CC22)."
                ),
                "supported_stations": list(_MRT_SCHEDULES.keys()),
            },
            indent=2,
        )

    payload: dict[str, Any] = {
        "status": "success",
        "timestamp_sgt": "2026-12-13T01:55:34+08:00",
        "data": _MRT_SCHEDULES[canonical],
    }
    return json.dumps(payload, indent=2)


def get_live_incidents() -> str:
    """Fetches active Singapore MRT service disruptions, delays, and LTA/SMRT advisories.

    Use this tool to check for live train faults, track or signalling delays, estimated
    additional travel times, and activated free regular or bridging bus services across
    Singapore MRT lines (including the East-West, North-South, and Circle Lines).

    Returns:
        A JSON-formatted string containing `status`, overall network health, a list of
        active incidents with affected stations and commuter advisories, and line-by-line
        operating statuses.
    """
    payload: dict[str, Any] = {
        "status": "success",
        "timestamp_sgt": "2026-12-13T01:55:34+08:00",
        "network_summary": "Partial delay on East-West Line (West sector); all other MRT lines operating normally.",
        "active_incidents": [
            {
                "incident_id": "INC-EWL-20261212-01",
                "line_name": "East-West Line",
                "line_code": "EWL",
                "operator": "SMRT Trains",
                "severity": "major_delay",
                "cause": "Track point fault near Clementi (EW23)",
                "affected_segment": "Jurong East (EW24) <-> Buona Vista (EW21)",
                "affected_stations": [
                    "Jurong East (EW24)",
                    "Clementi (EW23)",
                    "Dover (EW22)",
                    "Buona Vista (EW21)",
                ],
                "additional_travel_time_mins": 20,
                "free_regular_bus_activated": True,
                "free_bridging_bus_activated": True,
                "bridging_bus_sector": "Jurong East (EW24) <-> Clementi (EW23) <-> Dover (EW22) <-> Buona Vista (EW21)",
                "advisory": (
                    "Commuters travelling between Jurong East, Clementi, and Buona Vista on the East-West Line "
                    "should expect an additional 20 minutes of train travel time. Free regular bus and free "
                    "bridging bus services are available at designated bus stops outside affected stations. "
                    "Commuters at Buona Vista and Jurong East may also use the Circle Line (CCL) and "
                    "North-South Line (NSL), which are operating normally."
                ),
            }
        ],
        "line_statuses": [
            {"line_code": "EWL", "line_name": "East-West Line", "status": "delayed", "affected_sector": "EW24-EW21"},
            {"line_code": "NSL", "line_name": "North-South Line", "status": "normal", "affected_sector": None},
            {"line_code": "CCL", "line_name": "Circle Line", "status": "normal", "affected_sector": None},
            {"line_code": "NEL", "line_name": "North East Line", "status": "normal", "affected_sector": None},
            {"line_code": "DTL", "line_name": "Downtown Line", "status": "normal", "affected_sector": None},
            {"line_code": "TEL", "line_name": "Thomson-East Coast Line", "status": "normal", "affected_sector": None},
        ],
    }
    return json.dumps(payload, indent=2)


def compute_alternative_route(origin: str, destination: str) -> str:
    """Computes alternative public transport routes between two Singapore MRT stations during delays.

    Use this tool when commuters need step-by-step alternative bus, bridging shuttle,
    or rail detour options between Jurong East, Clementi, and Buona Vista stations,
    including estimated travel times and fares in SGD.

    Args:
        origin: Starting Singapore MRT station name or station code
            (e.g., "Jurong East", "Clementi", "Buona Vista", "EW24", "EW23", "EW21").
        destination: Target Singapore MRT station name or station code
            (e.g., "Jurong East", "Clementi", "Buona Vista", "EW24", "EW23", "EW21").

    Returns:
        A JSON-formatted string containing `status`, normalized `origin` and `destination`,
        normal MRT baseline duration, and ranked alternative route options with durations,
        fares in SGD, crowd levels, and turn-by-turn directions.
    """
    if not isinstance(origin, str) or not origin.strip() or not isinstance(destination, str) or not destination.strip():
        return json.dumps(
            {
                "status": "error",
                "message": "Both origin and destination stations must be non-empty strings.",
                "supported_stations": list(_MRT_SCHEDULES.keys()),
            },
            indent=2,
        )

    norm_origin = _normalize_station(origin)
    norm_destination = _normalize_station(destination)

    if norm_origin is None or norm_destination is None:
        unsupported: list[str] = []
        if norm_origin is None:
            unsupported.append(f"origin='{origin}'")
        if norm_destination is None:
            unsupported.append(f"destination='{destination}'")
        return json.dumps(
            {
                "status": "error",
                "queried_origin": origin,
                "queried_destination": destination,
                "message": (
                    f"Unrecognized station(s): {', '.join(unsupported)}. "
                    "Supported stations are Jurong East (NS1/EW24), Clementi (EW23), and Buona Vista (EW21/CC22)."
                ),
                "supported_stations": list(_MRT_SCHEDULES.keys()),
            },
            indent=2,
        )

    if norm_origin == norm_destination:
        return json.dumps(
            {
                "status": "error",
                "origin": norm_origin,
                "destination": norm_destination,
                "message": f"Origin and destination resolve to the same station ({norm_origin}). Please specify two distinct stations.",
            },
            indent=2,
        )

    normal_mrt_mins: dict[tuple[str, str], int] = {
        ("Jurong East", "Clementi"): 4,
        ("Clementi", "Jurong East"): 4,
        ("Clementi", "Buona Vista"): 5,
        ("Buona Vista", "Clementi"): 5,
        ("Jurong East", "Buona Vista"): 9,
        ("Buona Vista", "Jurong East"): 9,
    }

    routes = _ALTERNATIVE_ROUTES[(norm_origin, norm_destination)]
    baseline_mins = normal_mrt_mins[(norm_origin, norm_destination)]

    payload: dict[str, Any] = {
        "status": "success",
        "origin": norm_origin,
        "destination": norm_destination,
        "normal_ewl_train_duration_mins": baseline_mins,
        "current_ewl_delayed_duration_mins": baseline_mins + 20,
        "alternatives_count": len(routes),
        "alternatives": routes,
    }
    return json.dumps(payload, indent=2)
