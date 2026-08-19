class ResponseSchemas:
    SIGNUP_LOGIN_SUCCESSFUL_SCHEMA = {
        'accessToken': str,
        'refreshToken': str,
        'success': True,
        'user': {
            'email': str,
            'name': str
               }
        }

    SIGNUP_WITH_MISSING_DATA_FAILED_SCHEMA = {
        'success': False,
        'message': "Email, password and name are required fields"
    }

    REPEATED_SIGNUP_FAILED_SCHEMA = {
        'success': False,
        'message': "User already exists"
    }

    LOGIN_WITH_INCORRECT_DATA_FAILED_SCHEMA = {
        "success": False,
        "message": "email or password are incorrect"
    }

    USER_DATA_EDIT_SUCCESSFUL_SCHEMA = {
        "success": True,
        "user": {
            "email": str,
            "name": str
        }
    }

    NO_AUTH_FAILED_SCHEMA = {
        "success": False,
        "message": "You should be authorised"
    }

    ORDER_CREATION_SUCCESSFUL_SCHEMA = {
        "name": str,
        "order": {
            "number": int
        },
        "success": True
    }

    ORDER_CREATION_WITHOUT_INGREDIENTS_FAILED_SCHEMA = {
        "success": False,
        "message": "Ingredient ids must be provided"
    }

    GET_ORDERS_FOR_USER_SUCCESSFUL_SCHEMA = {
        "success": True,
        "orders": [
            {
                "ingredients":list,
                "_id": str,
                "status": str,
                "number": int,
                "createdAt": str,
                "updatedAt": str
            }
        ],
        "total": int,
        "totalToday": int
    }
