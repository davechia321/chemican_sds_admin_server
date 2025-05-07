schema = {
    "type": "record",
    "name": "AccessLog",
    "fields": [
        {
            "name": "timestamp",
            "type": [
                "null",
                {
                    "type": "long",
                    "logicalType": "timestamp-micros"
                }
            ],
            "default": None
        },
        {
            "name": "id",
            "type": [
                "null",
                "string"
            ]
        },
        {
            "name": "traceId",
            "type": [
                "null",
                "string"
            ]
        },
        {
            "name": "ip",
            "type": [
                "null",
                "string"
            ]
        },
        {
            "name": "userAgent",
            "type": [
                "null",
                "string"
            ]
        },
        {
            "name": "method",
            "type": [
                "null",
                "string"
            ]
        },
        {
            "name": "route",
            "type": [
                "null",
                "string"
            ]
        },
        {
            "name": "path",
            "type": [
                "null",
                "string"
            ]
        },
        {
            "name": "query",
            "type": [
                "null",
                "string"
            ]
        },
        {
            "name": "status",
            "type": [
                "null",
                "int"
            ]
        },
        {
            "name": "duration",
            "type": [
                "null",
                "int"
            ]
        },
        {
            "name": "requestSize",
            "type": [
                "null",
                "int"
            ]
        },
        {
            "name": "responseSize",
            "type": [
                "null",
                "int"
            ]
        },
        {
            "name": "body",
            "type": [
                "null",
                "string"
            ],
            "default": None,
        },
        {
            "name": "userId",
            "type": [
                "null",
                "string"
            ],
            "default": None,
        },
        {
            "name": "companyId",
            "type": [
                    "null",
                    "string"
            ],
            "default": None,
        }
    ]
}
