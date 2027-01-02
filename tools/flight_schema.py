SEARCH_FLIGHTS_SCHEMA = {
    "type": "function",
    "function": {
        "name": "search_flights",
        "description": "Search available flights for a route and date. ",
        "parameters": {
            "type": "object",
            "properties": {
                "origin": {
                    "type": "string",
                    "description": "Origin airport's 3-letter IATA code, e.g DEL. ",
                },
                "destination": {
                    "type": "string",
                    "description": "Destination aiport's 3-letter IATA code, e.g BLR. ",
                },
                "departure_date": {
                    "type": "string",
                    "description": "Departure date in YYYY-MM-DD format. ",                 
                },
                "passengers": {
                    "type": "array",
                    "description": "Passenger counts by type.",
                    "minItems": 1,
                    "items": {
                        "type": "object",
                        "properties": {
                            "type": {
                                "type": "string",
                                "enum": ["adult", "child"],
                            },
                            "count": {
                                "type": "integer",
                                "minimum": 1,
                            },
                        },
                        "required": ["type", "count"],
                        "additionalProperties": False,
                    },
                }
            },  
            "required": ["origin", "destination", "departure_date", "passengers"],
            "additionalProperties": False              
            }
        }
    }